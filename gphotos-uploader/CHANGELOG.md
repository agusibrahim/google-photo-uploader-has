# Changelog

All notable changes to this project will be documented in this file.

## [1.0.1] - 2026-04-12

### Fixed
- Fix manifest step to use correct reference for image_name
- Update gpmc package hash to match latest version
- Fix Dockerfile to use --break-system-packages for pip install

### Added
- Detailed debug logging for filesystem troubleshooting
- Show all files in watched folder (not just matching ones)
- Display absolute paths and permissions for better visibility
- List contents of /media, /share, /config on startup

## [1.0.0] - 2026-04-12

### Added
- Initial release of Google Photos Uploader for Home Assistant
- Monitor folder and auto-upload to Google Photos
- Support for multiple file formats (JPG, PNG, HEIC, MP4, MOV, WEBP)
- Auto-delete files after successful upload
- Configurable via Home Assistant UI
- Support for `/media`, `/share`, and SMB/NAS mounts

### Features
- Unlimited original quality uploads
- Real-time file monitoring using inotify
- Multi-architecture support (aarch64, amd64)
- Comprehensive error handling and retry logic
- Detailed logging for troubleshooting

[1.0.1]: https://github.com/agusibrahim/google-photo-uploader-has/releases/tag/v1.0.1
[1.0.0]: https://github.com/agusibrahim/google-photo-uploader-has/releases/tag/v1.0.0
