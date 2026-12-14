[app]
title = quorly_android_project_fixed
package.name = aquorlyandroidprojectfixed
package.domain = com.webapp
source.dir = .
source.include_exts = spec,py,txt,png,jpg,jpeg,kv,atlas,json,ttf,otf,wav,mp3,ogg,gif,webp,xml,csv
source.exclude_dirs = .git,.github,bin,.buildozer,__pycache__,venv,.venv
version = 1.0
requirements = python3,kivy,requests,urllib3,chardet,idna,certifi
orientation = all
fullscreen = 0
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.numeric_version = __VC__
android.release_artifact = apk

[buildozer]
log_level = 2
warn_on_root = 1
