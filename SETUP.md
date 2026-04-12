# Setup Guide - Google Photos Uploader Home Assistant App

## 🚀 Quick Start (Testing Lokal)

### 1. Install sebagai Local App

```bash
# SSH ke Home Assistant
ssh root@homeassistant.local

# Copy folder app
mkdir -p /addons/gphotos-uploader
# Copy semua file dari gphotos-app/ ke /addons/gphotos-uploader
```

Lalu di Home Assistant UI:
- **Settings → Apps → App Store → ⋮ → Add local app**
- Pilih folder `gphotos-uploader`

### 2. Untuk Testing Lokal (Build Sendiri)

Edit `config.yaml` di Home Assistant:

```yaml
# Comment out baris image untuk build lokal
# image: "ghcr.io/agusibrahim/google-photo-uploader-has"
```

Restart app, Supervisor akan build lokal (5-10 menit).

---

## 📦 Publish ke GitHub (Untuk Release Public)

### Langkah 1: Push ke GitHub

```bash
cd /path/to/gphotos-app
git init
git add .
git commit -m "Initial release v1.0.0"
git branch -M main
git remote add origin https://github.com/agusibrahim/google-photo-uploader-has.git
git push -u origin main
```

### Langkah 2: Settings GitHub Repository

Buka repository di GitHub: **Settings → General**

1. **Features**
   - ✅ Issues
   - ✅ Actions
   - ✅ Discussions

2. **Actions → General → Workflow permissions**
   - Pilih: **Read and write permissions**
   - ✅ Allow GitHub Actions to create and approve pull requests
   - ✅ Allow GitHub Actions to run approved pull requests
   - Click **Save**

3. **Important:** Pastikan repository name sudah benar: `google-photo-uploader-has` (bukan folder name)

### Langkah 3: Enable Container Registry

1. Buka: **https://github.com/agusibrahim?tab=packages**
2. Pastikan package "google-photo-uploader-has" ada
3. Klik package → **Package settings → Change visibility**
4. Pilih **Public**
5. Click **Change visibility** (confirm)

### Langkah 4: Trigger Build

Build otomatis jalan saat push ke `main`. Atau trigger manual:

1. Buka repository di GitHub
2. Klik **Actions** tab
3. Pilih workflow "Builder"
4. Klik **Run workflow → Run workflow**

Tunggu build selesai (5-15 menit).

**Workflow yang tersedia:**
- **Builder** - Build dan publish Docker image (otomatis saat push ke main)
- **Lint** - Validasi config dan struktur app
- **Build app** - Reusable workflow untuk builder

---

## ✅ Setelah Build Selesai

### Install di Home Assistant

1. **Settings → Apps → App Store → ⋮ → Add custom repository**
2. Masukkan: `https://github.com/agusibrahim/google-photo-uploader-has`
3. Click **Add**
4. Install "Google Photos Uploader"

### Update Version untuk Release Baru

1. Edit `config.yaml`:
   ```yaml
   version: "1.0.1"  # Increment version
   ```

2. Edit `CHANGELOG.md`:
   ```markdown
   ## 1.0.1 (2026-04-12)

   - Fix bug xyz
   - Add feature abc
   ```

3. Commit dan push:
   ```bash
   git add config.yaml CHANGELOG.md
   git commit -m "Bump version to 1.0.1"
   git push
   ```

4. Build otomatis jalan dengan tag version baru.

---

## 🔧 Troubleshooting

### Error: 401 / denied

**Problem:** Image belum ada atau private

**Solution:**
- Untuk testing: Comment out `image` line di config.yaml
- Untuk release: Pastikan GitHub Package visibility = Public

### Build Gagal

**Cek:**
1. Actions permissions: **Read and write**
2. Package visibility: **Public**
3. Architecture support: aarch64, amd64, armv7

### App Not Starting

**Cek logs:**
```bash
# SSH ke Home Assistant
ssh root@homeassistant.local

# Cek app logs
ha addons logs gphotos-uploader
```

---

## 📋 Checklist Release

- [ ] Update version di `config.yaml`
- [ ] Update CHANGELOG.md
- [ ] Commit dan push ke main
- [ ] Tunggu build selesai di Actions
- [ ] Verify package ada di ghcr.io
- [ ] Test install di Home Assistant
- [ ] Create GitHub Release (optional)
