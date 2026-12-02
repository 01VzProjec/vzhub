# edit.py - CORRECAO: Kotlin 1.9.24 -> 2.0.21 + Gradle 9 -> 8.9
# Roda: python3 edit.py
# Faz: arruma plugin compose, AGP, Gradle wrapper, compiler extension

import pathlib, textwrap
ROOT = pathlib.Path(".")
def w(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(content), encoding="utf-8")
    print(f"OK: {path}")

# 1. gradle-wrapper - volta para 8.9, que funciona com AGP 8.7
w("gradle/wrapper/gradle-wrapper.properties", """\
    distributionBase=GRADLE_USER_HOME
    distributionPath=wrapper/dists
    distributionUrl=https\\://services.gradle.org/distributions/gradle-8.9-bin.zip
    networkTimeout=10000
    validateDistributionUrl=true
    zipStoreBase=GRADLE_USER_HOME
    zipStorePath=wrapper/dists
""")

# 2. libs.versions - Kotlin 2.0.21, AGP 8.7.3, KSP 2.0.21
w("gradle/libs.versions.toml", """\
    [versions]
    agp = "8.7.3"
    kotlin = "2.0.21"
    composeBom = "2024.10.00"
    coreKtx = "1.13.1"
    coil = "2.7.0"
    jgit = "6.10.0.202406032230-r"
    datastore = "1.1.1"
    room = "2.6.1"
    okhttp = "4.12.0"
    lifecycle = "2.8.6"

    [libraries]
    androidx-core-ktx = { group = "androidx.core", name = "core-ktx", version.ref = "coreKtx" }
    coil-compose = { group = "io.coil-kt", name = "coil-compose", version.ref = "coil" }
    coil-gif = { group = "io.coil-kt", name = "coil-gif", version.ref = "coil" }
    jgit = { group = "org.eclipse.jgit", name = "org.eclipse.jgit", version.ref = "jgit" }
    datastore-prefs = { group = "androidx.datastore", name = "datastore-preferences", version.ref = "datastore" }
    room-runtime = { group = "androidx.room", name = "room-runtime", version.ref = "room" }
    room-ktx = { group = "androidx.room", name = "room-ktx", version.ref = "room" }
    okhttp = { group = "com.squareup.okhttp3", name = "okhttp", version.ref = "okhttp" }
    lifecycle-viewmodel-compose = { group = "androidx.lifecycle", name = "lifecycle-viewmodel-compose", version.ref = "lifecycle" }

    [plugins]
    android-application = { id = "com.android.application", version.ref = "agp" }
    android-library = { id = "com.android.library", version.ref = "agp" }
    kotlin-android = { id = "org.jetbrains.kotlin.android", version.ref = "kotlin" }
    kotlin-compose = { id = "org.jetbrains.kotlin.plugin.compose", version.ref = "kotlin" }
    ksp = { id = "com.google.devtools.ksp", version = "2.0.21-1.0.25" }
""")

# 3. app/build - corrige compiler extension para Kotlin 2.0
p = ROOT / "app/build.gradle.kts"
if p.exists():
    t = p.read_text(encoding="utf-8")
    # Kotlin 2.0 usa compiler 1.5.14, nao 1.5.15
    t = t.replace('kotlinCompilerExtensionVersion = "1.5.15"', 'kotlinCompilerExtensionVersion = "1.5.14"')
    p.write_text(t, encoding="utf-8")
    print("OK: app/build.gradle.kts - compiler 1.5.14")

print("FIM - Agora e Kotlin 2.0.21 + AGP 8.7.3 + Gradle 8.9, o plugin compose existe.")
print("Roda: git add . && git commit -m 'fix kotlin 2.0' && git push")