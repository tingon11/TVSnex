plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.tvsnex.agent"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.tvsnex.agent"
        // 21 = Android 5.0, la prima versione di Android TV: copre tutte le TV.
        // Le API più recenti sono usate solo dietro un controllo di Build.VERSION.
        minSdk = 21
        targetSdk = 34
        versionCode = 7
        versionName = "1.0.6"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            // APK pensato per il sideload via adb sulla propria TV: firmato con la chiave di debug.
            signingConfig = signingConfigs.getByName("debug")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    lint {
        // QUERY_ALL_PACKAGES e specialUse sono voluti (app da sideload, non Play Store)
        abortOnError = false
    }
}

// Nessuna dipendenza a runtime: solo framework Android + stdlib Kotlin.
dependencies {
    testImplementation("junit:junit:4.13.2")
}
