[app]

# (str) Title of your application
title = Controle Estudos
name = controle_estudos

# (str) Package name
package.name = controleestudos

# (str) Package domain (needed for android/ios packaging)
package.domain = org.estudos

# (str) Source code where the main.py lives
source.dir = android_app

# (str) The main entry point
source.main = main.py

# (str) Application versioning
version = 0.1.0

# (list) Application requirements
requirements = python3,kivy,pyjnius==1.4.2

# (str) Supported orientation (one of landscape, portrait or all)
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (str) The format used to package the app for release mode (aab or apk or aar).
android.release_artifact = apk
# (str) The format used to package the app for debug mode (apk or aar).
android.debug_artifact = apk

# (list) Permissions
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,POST_NOTIFICATIONS

# (str) Path to an icon file
icon.filename = android_app/assets/icon.png

[buildozer]
log_level = 2

[android]
# (str) Android API to use
android.api = 33

# (str) Minimum API your APK will support
android.minapi = 24

# (str) Target API
android.ndk_api = 24

# (list) Target architectures
android.archs = arm64-v8a
android.arch = arm64-v8a

# (str) Keystore for release builds
android.release_keystore = android_app/controle_estudos.keystore
android.release_keyalias = controleestudos
android.release_keystore_pass = ControleEstudos@2025
android.release_keyalias_pass = ControleEstudos@2025
