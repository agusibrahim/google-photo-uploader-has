# Setup Guide - Google Photos Uploader Home Assistant App

## 📦 Repository Structure

```
google-photo-uploader-has/
├── .github/
│   └── workflows/
│       ├── builder.yaml      # Main build workflow
│       ├── build-app.yaml    # Reusable build workflow
│       └── lint.yaml         # Lint workflow
├── gphotos-uploader/         # App directory (matches slug)
│   ├── rootfs/
│   │   ├── etc/services.d/gphotos/
│   │   │   ├── run           # Startup script
│   │   │   └── finish        # Shutdown script
│   │   └── usr/bin/
│   │       └── gphotos_uploader.py  # Main Python script
│   ├── translations/
│   │   └── en.json          # UI translations
│   ├── CHANGELOG.md         # Version history
│   ├── config.yaml          # App configuration
│   ├── Dockerfile           # Container build
│   ├── README.md            # App documentation
│   ├── repository.yaml      # Repository info
│   └── requirements.txt     # Python dependencies
├── LICENSE                  # MIT License
└── README.md                # Repository README
```

---

## 🚀 Installation Methods

### Option 1: Add Custom Repository in Home Assistant

1. Go to **Settings → Apps → App Store**
2. Click **⋮** → **Add custom repository**
3. Enter: `https://github.com/agusibrahim/google-photo-uploader-has`
4. Click **Add**
5. Find "Google Photos Uploader" and click **Install**

### Option 2: Local Development

```bash
# SSH to Home Assistant
ssh root@homeassistant.local

# Copy app directory
mkdir -p /addons/gphotos-uploader
# Copy all files from gphotos-uploader/ to /addons/gphotos-uploader

# In Home Assistant UI:
# Settings → Apps → App Store → ⋮ → Add local app
# Select gphotos-uploader folder
```

---

## ⚙️ Configuration

After installation, configure the app:

1. Go to **Settings → Apps → Google Photos Uploader**
2. Click **Configuration**
3. Fill in your settings:

```yaml
auth_data: "your_auth_data_here"  # Required - Get from ReVanced or HTTP Toolkit
watched_folder: "/media"           # Folder to monitor
delete_after_upload: true          # Delete files after upload
file_extensions:
  - .jpg
  - .jpeg
  - .png
  - .heic
  - .mp4
  - .mov
  - .webp
scan_interval: 10                  # Check interval in seconds
```

---

## 🔑 Getting AUTH_DATA

### Method 1: ReVanced (No Root Required)

1. Install [Google Photos ReVanced](https://github.com/j-hc/revanced-magisk-module/releases)
2. Enable USB debugging on Android
3. Connect via ADB:
   ```bash
   adb logcat | grep "auth%2Fphotos.native"
   ```
4. Open Google Photos ReVanced and log in
5. Copy the full `AUTH_DATA` string from log output

### Method 2: HTTP Toolkit (Root Required)

1. Install [HTTP Toolkit](https://httptoolkit.com)
2. Connect Android via ADB
3. Filter: `contains(https://www.googleapis.com/auth/photos.native)`
4. Open Google Photos and copy auth token from request body

---

## 📁 Setting Up Media Folders

### Using Home Assistant Media Paths

| Path | Description |
|------|-------------|
| `/media` | Default media folder |
| `/share` | Shared files folder |
| `/config` | Configuration folder |

### Using SMB/NAS Shares

1. Go to **Settings → Storage**
2. Add your SMB/NAS share
3. Mount to `/media/nas` or similar
4. Update app config: `watched_folder: "/media/nas/photos"`

---

## 🔧 Development

### Building Locally

To test changes without pushing to GitHub:

1. Edit `config.yaml` in the app directory:
   ```yaml
   # Comment out image line for local build
   # image: "ghcr.io/agusibrahim/google-photo-uploader-has"
   ```

2. Install as local app in Home Assistant
3. Supervisor will build the image locally (5-10 minutes)

### Publishing Updates

1. Update version in `gphotos-uploader/config.yaml`:
   ```yaml
   version: "1.0.1"
   ```

2. Update `gphotos-uploader/CHANGELOG.md`:
   ```markdown
   ## 1.0.1 (2026-04-12)
   - Fix bug xyz
   - Add feature abc
   ```

3. Commit and push:
   ```bash
   git add gphotos-uploader/config.yaml gphotos-uploader/CHANGELOG.md
   git commit -m "Bump version to 1.0.1"
   git push
   ```

4. Build automatically triggers in GitHub Actions

---

## 🔍 Troubleshooting

### Build Errors in GitHub Actions

**Problem**: "Add-on configuration file not found"

**Solution**: Check that:
- `config.yaml` exists in `gphotos-uploader/` directory
- Directory name matches the `slug` in config.yaml
- Workflow files are in `.github/workflows/` at repository root

**Problem**: "401 Unauthorized" / "denied"

**Solution**:
- Ensure GitHub Package visibility is set to **Public**
- Check Actions workflow permissions: **Read and write permissions**

### App Not Starting

Check logs:
```bash
# SSH to Home Assistant
ssh root@homeassistant.local
ha addons logs gphotos-uploader
```

Common issues:
- Missing `auth_data` in configuration
- Invalid `auth_data` token (expired or incorrect)
- Folder permission issues

### Files Not Being Uploaded

1. Check the watched folder path is correct
2. Verify file extensions match configured list
3. Check app logs for errors
4. Ensure Google Photos account is accessible

---

## 📋 GitHub Settings Checklist

Before the first build, ensure these settings are correct:

### Repository Settings
- [ ] Settings → General → Features: Actions enabled
- [ ] Settings → Actions → General → Workflow permissions: **Read and write permissions**
- [ ] Settings → Actions → General: **Allow GitHub Actions to create and approve pull requests**

### Container Registry
- [ ] Navigate to: https://github.com/agusibrahim?tab=packages
- [ ] Find `google-photo-uploader-has` package
- [ ] Package settings → Change visibility → **Public**

---

## 🎯 Quick Start Summary

1. **Clone this repository**
2. **Push to your GitHub** (or fork and push to your fork)
3. **Configure GitHub settings** (workflow permissions, package visibility)
4. **Add repository in Home Assistant**: `https://github.com/agusibrahim/google-photo-uploader-has`
5. **Install the app**
6. **Configure with your AUTH_DATA**
7. **Start uploading photos!**

---

## 📝 Notes

- The app directory name (`gphotos-uploader`) must match the `slug` in `config.yaml`
- GitHub Actions builds automatically on push to `main` branch
- PR builds are created but not published
- Only builds from `main` branch are published to the registry
