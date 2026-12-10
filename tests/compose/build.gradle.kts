val material3 = providers.gradleProperty("material3").getOrElse("1.5.0")

plugins {
    id("com.android.library") version "9.5.3"
    id("org.jetbrains.kotlin.plugin.compose") version "2.4.21"
}

android {
    namespace = "dev.m3e.verify"
    compileSdk = 36
    defaultConfig { minSdk = 23 }
    sourceSets["main"].kotlin.directories += "snippets"
}

dependencies {
    implementation(platform("androidx.compose:compose-bom:2026.12.00"))
    implementation("androidx.compose.material3:material3:$material3")
    implementation("androidx.compose.material3:material3-adaptive-navigation-suite:1.5.0")
    implementation("androidx.compose.material3.adaptive:adaptive:1.3.0")
    implementation("androidx.compose.material3.adaptive:adaptive-layout:1.3.0")
    implementation("androidx.compose.material3.adaptive:adaptive-navigation:1.3.0")
    implementation("androidx.compose.material:material-icons-core:1.7.8")
    implementation("androidx.graphics:graphics-shapes:1.0.1")
}
