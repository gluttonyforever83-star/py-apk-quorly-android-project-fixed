QUORLY — исправленная Android-сборка

В архиве main.py, buildozer.spec и .github/workflows/build.yml.

1. Распакуйте архив в корень репозитория GitHub, сохранив папку .github/workflows.
2. Замените старые файлы новыми и отправьте изменения в main или master.
3. В GitHub откройте Actions и запустите Build Quorly APK.
4. После успешной сборки скачайте quorly-debug-apk из Artifacts.

Исправление: workflow и Buildozer теперь используют один SDK: /usr/local/lib/android/sdk.
Workflow устанавливает platform-tools, Android platform 35 и build-tools 35.0.0.
Buildozer skip_update включён потому, что компоненты уже установлены заранее; так он не
пытается скачать недоступный prerelease build-tools 38.0.0rc1.
