# Google Photos Uploader - Home Assistant App 

Automatically upload photos from Home Assistant to Google Photos in **original quality** without consuming storage space.

## Features

- 🖼️ **Unlimited Uploads** - Upload in original quality without using Google Photos storage
- 📁 **Flexible Media Sources** - Monitor `/media`, `/share`, or mounted SMB/NAS shares
- 🔄 **Auto-Cleanup** - Optionally delete files after successful upload
- 🎯 **Smart Detection** - Automatically detects new photo and video files
- 📡 **Real-time Monitoring** - Uses inotify for instant file detection

## Installation

### Option 1: Add Local Repository (Development)

1. **Copy the app folder to your Home Assistant:**

   ```bash
   # Via SSH
   ssh root@homeassistant.local
   mkdir -p /addons/gphotos-uploader
   # Copy all files to /addons/gphotos-uploader
   ```

2. **Add repository in Home Assistant:**

   - Go to **Settings → Apps → App Store**
   - Click **⋮** → **Add local app**
   - Select the `gphotos-uploader` folder

3. **Install the app:**

   - Find "Google Photos Uploader" in the app store
   - Click **Install**

### Option 2: Add Custom Repository (Production)

1. Push this repository to GitHub
2. Go to **Settings → Apps → App Store**
3. Click **⋮** → **Add custom repository**
4. Enter: `https://github.com/agusibrahim/google-photo-uploader-has`
5. Install the app from the store

## Configuration

### Get Your AUTH_DATA

**Required:** You need an authentication token from Google Photos.

#### Method 1: ReVanced (No Root Required)

1. Install [Google Photos ReVanced](https://github.com/j-hc/revanced-magisk-module/releases)
2. Enable USB debugging on your Android device
3. Connect via ADB and run:

   ```bash
   adb logcat | grep "auth%2Fphotos.native"
   ```

4. Open Google Photos ReVanced and log in
5. Copy the full `AUTH_DATA` string from the log output

#### Method 2: HTTP Toolkit (Root Required)

1. Install [HTTP Toolkit](https://httptoolkit.com)
2. Connect your Android device via ADB
3. Filter for: `contains(https://www.googleapis.com/auth/photos.native)`
4. Open Google Photos and find the auth token in the request body

### App Configuration

Go to **Settings → Apps → Google Photos Uploader → Configuration**:

| Option | Default | Description |
|--------|---------|-------------|
| `auth_data` | *required* | Your Google Photos authentication token |
| `watched_folder` | `/media` | Folder to monitor for new photos |
| `delete_after_upload` | `true` | Delete files after successful upload |
| `file_extensions` | `[".jpg", ".jpeg", ".png", ".heic", ".mp4", ".mov", ".webp"]` | File extensions to monitor |
| `scan_interval` | `10` | Check interval in seconds |

## Usage

### Setting Up Media Folders

Home Assistant provides several mounted paths you can use:

| Path | Description |
|------|-------------|
| `/media` | Default media folder |
| `/share` | Shared files folder |
| `/config` | Configuration folder |

### Using with SMB/NAS Shares

1. Mount your SMB share in Home Assistant:
   - Go to **Settings → Storage**
   - Add your SMB/NAS share
   - Mount it to `/media/nas` or similar

2. Update the app configuration:
   ```yaml
   watched_folder: "/media/nas/photos"
   ```

### Starting the App

1. Open the app: **Settings → Apps → Google Photos Uploader**
2. Click **Configuration** and set your options
3. Click **Save**
4. Start the app
5. Check the logs: **Logs** tab

### Verifying It Works

1. Check the logs for: `[READY] Waiting for new files...`
2. Copy a photo to your watched folder
3. Watch the logs for:
   - `[NEW] Found new file: ...`
   - `[UPLOAD] Uploading: ...`
   - `[SUCCESS] Uploaded: ...`
   - `[DELETE] Removed: ...` (if enabled)

## Troubleshooting

### "AUTH_DATA is required"

- Make sure you've set the `auth_data` in the configuration
- Follow the instructions above to get your authentication token

### "Failed to connect to Google Photos"

- Your `auth_data` may be expired or invalid
- Try generating a new auth token
- Make sure you copied the entire token string

### Files Not Being Deleted

- Check that `delete_after_upload` is set to `true`
- Verify file permissions on the watched folder
- Check logs for permission errors

### SMB Share Not Working

- Ensure your SMB share is mounted in Home Assistant first
- Use the correct mount path (check in **Settings → Storage**)
- Verify the folder path exists

## Building the Container

For development, comment out the `image` key in `config.yaml`:

```yaml
# image: "ghcr.io/yourusername/gphotos-uploader"
```

The Supervisor will build the app locally. Remember to uncomment it before pushing to production.

## Credits

Based on [google_photos_mobile_client](https://github.com/xob0t/google_photos_mobile_client)

## License

MIT License
# google-photo-uploader-has
