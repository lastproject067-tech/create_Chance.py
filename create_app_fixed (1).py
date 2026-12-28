import os

files = {
    "settings.gradle.kts": r'''
pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "IRoboController"
include(":app")
''',

    "build.gradle.kts": r'''
plugins {
    id("com.android.application") version "8.7.3" apply false
    id("org.jetbrains.kotlin.android") version "2.0.21" apply false
}
''',

    "gradle.properties": r'''
org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
android.nonTransitiveRClass=true
''',

    "app/build.gradle.kts": r'''
plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.example.robotcontroller"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.example.robotcontroller"
        minSdk = 24
        targetSdk = 35
        versionCode = 1
        versionName = "1.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("com.google.android.material:material:1.12.0")
    implementation("androidx.constraintlayout:constraintlayout:2.2.0")
    implementation("androidx.recyclerview:recyclerview:1.3.2")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.8.1")
}
''',

    "app/src/main/AndroidManifest.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />

    <uses-permission android:name="android.permission.BLUETOOTH" android:maxSdkVersion="30" />
    <uses-permission android:name="android.permission.BLUETOOTH_ADMIN" android:maxSdkVersion="30" />
    <uses-permission android:name="android.permission.BLUETOOTH_CONNECT" />
    <uses-permission android:name="android.permission.BLUETOOTH_SCAN" />

    <application
        android:allowBackup="true"
        android:label="Chance IROBO"
        android:supportsRtl="true"
        android:theme="@style/Theme.IRoboController"
        android:usesCleartextTraffic="true">

        <activity
            android:name=".ui.HomeActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <activity android:name=".ui.ConnectingActivity" android:exported="false" />
        <activity android:name=".ui.ConnectionSuccessActivity" android:exported="false" />
        <activity android:name=".ui.VoiceControlActivity" android:exported="false" />
        <activity android:name=".ui.ManualControlActivity" android:exported="false" />
        <activity android:name=".ui.RobotStatusActivity" android:exported="false" />
        <activity android:name=".ui.NotificationsActivity" android:exported="false" />
        <activity android:name=".ui.RecordingsActivity" android:exported="false" />

    </application>
</manifest>
''',

    "app/src/main/res/values/colors.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="navy_dark">#0B2252</color>
    <color name="navy_primary">#0F2D6B</color>
    <color name="blue_primary">#1976D2</color>
    <color name="blue_light">#E3F2FD</color>
    <color name="green_primary">#1B9E4B</color>
    <color name="green_light">#E8F5E9</color>
    <color name="purple_primary">#5E35B1</color>
    <color name="purple_light">#EDE7F6</color>
    <color name="red_danger">#D32F2F</color>
    <color name="red_light">#FFEBEE</color>
    <color name="orange_warn">#F57C00</color>
    <color name="orange_light">#FFF3E0</color>
    <color name="bg_light">#F4F6FA</color>
    <color name="card_white">#FFFFFF</color>
    <color name="text_dark">#111827</color>
    <color name="text_muted">#6B7280</color>
    <color name="border_gray">#E5E7EB</color>
</resources>
''',

    "app/src/main/res/values/strings.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Chance IROBO</string>
</resources>
''',

    "app/src/main/res/values/themes.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.IRoboController" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <item name="colorPrimary">@color/navy_primary</item>
        <item name="colorPrimaryVariant">@color/navy_dark</item>
        <item name="colorOnPrimary">@color/card_white</item>
        <item name="colorSecondary">@color/blue_primary</item>
        <item name="android:statusBarColor">@color/navy_dark</item>
    </style>
</resources>
''',

    "app/src/main/res/drawable/bg_card_rounded.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/card_white" />
    <corners android:radius="14dp" />
    <stroke android:width="1dp" android:color="@color/border_gray" />
</shape>
''',

    "app/src/main/res/drawable/bg_badge_rounded.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/green_light" />
    <corners android:radius="20dp" />
    <stroke android:width="1dp" android:color="@color/green_primary" />
</shape>
''',

    "app/src/main/res/drawable/bg_button_circle_green.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <solid android:color="@color/green_primary" />
    <stroke android:width="6dp" android:color="@color/green_light" />
</shape>
''',

    "app/src/main/res/drawable/bg_button_circle_red.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <solid android:color="@color/red_danger" />
</shape>
''',

    "app/src/main/res/layout/activity_home.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_light"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:gravity="center_horizontal"
        android:orientation="vertical"
        android:padding="20dp">

        <ImageView
            android:layout_width="110dp"
            android:layout_height="110dp"
            android:layout_marginTop="12dp"
            android:background="@drawable/bg_badge_rounded"
            android:contentDescription="Robot Logo"
            android:padding="18dp"
            android:src="@android:drawable/ic_menu_compass"
            android:tint="@color/navy_primary" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="14dp"
            android:text="ROBOT CONTROLLER"
            android:textColor="@color/text_dark"
            android:textSize="24sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="4dp"
            android:gravity="center"
            android:text="Choose connection and control mode for IROBO"
            android:textColor="@color/text_muted"
            android:textSize="14sp" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:orientation="horizontal">

            <LinearLayout
                android:id="@+id/btnWifi"
                android:layout_width="0dp"
                android:layout_height="120dp"
                android:layout_marginEnd="8dp"
                android:layout_weight="1"
                android:background="@color/blue_primary"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="12dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Wi-Fi"
                    android:textColor="@color/card_white"
                    android:textSize="18sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tvWifiStatus"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:text="Not Connected"
                    android:textColor="@color/blue_light"
                    android:textSize="13sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/btnBluetooth"
                android:layout_width="0dp"
                android:layout_height="120dp"
                android:layout_marginStart="8dp"
                android:layout_weight="1"
                android:background="@color/navy_primary"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="12dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Bluetooth"
                    android:textColor="@color/card_white"
                    android:textSize="18sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tvBluetoothStatus"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:text="Not Connected"
                    android:textColor="@color/blue_light"
                    android:textSize="13sp" />
            </LinearLayout>
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            android:orientation="horizontal">

            <LinearLayout
                android:id="@+id/btnVoiceController"
                android:layout_width="0dp"
                android:layout_height="120dp"
                android:layout_marginEnd="8dp"
                android:layout_weight="1"
                android:background="@color/green_primary"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="12dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:gravity="center"
                    android:text="Voice\nController"
                    android:textColor="@color/card_white"
                    android:textSize="18sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/btnManualControl"
                android:layout_width="0dp"
                android:layout_height="120dp"
                android:layout_marginStart="8dp"
                android:layout_weight="1"
                android:background="@color/purple_primary"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="12dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:gravity="center"
                    android:text="Manual\nControl"
                    android:textColor="@color/card_white"
                    android:textSize="18sp"
                    android:textStyle="bold" />
            </LinearLayout>
        </LinearLayout>

        <TextView
            android:id="@+id/tvConnectNotice"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:background="@color/navy_dark"
            android:gravity="center"
            android:padding="14dp"
            android:text="ⓘ First connect to ESP32 via Wi-Fi or Bluetooth"
            android:textColor="@color/card_white"
            android:textSize="14sp"
            android:textStyle="bold" />

    </LinearLayout>
</ScrollView>
''',

    "app/src/main/res/layout/activity_connecting.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/card_white"
    android:orientation="vertical">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:background="@color/navy_primary"
        android:gravity="center_vertical"
        android:paddingHorizontal="16dp">

        <Button
            android:id="@+id/btnBackConnecting"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:backgroundTint="@color/navy_dark"
            android:text="Back"
            android:textColor="@color/card_white" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="16dp"
            android:text="Connecting..."
            android:textColor="@color/card_white"
            android:textSize="19sp"
            android:textStyle="bold" />
    </LinearLayout>

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:gravity="center"
        android:orientation="vertical"
        android:padding="28dp">

        <ImageView
            android:id="@+id/ivConnectingMethod"
            android:layout_width="88dp"
            android:layout_height="88dp"
            android:contentDescription="Connection Method"
            android:src="@android:drawable/stat_sys_data_bluetooth"
            android:tint="@color/blue_primary" />

        <TextView
            android:id="@+id/tvConnectingMessage"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:gravity="center"
            android:text="Connecting to ESP32..."
            android:textColor="@color/text_dark"
            android:textSize="19sp"
            android:textStyle="bold" />

        <ProgressBar
            android:id="@+id/progressConnecting"
            android:layout_width="56dp"
            android:layout_height="56dp"
            android:layout_marginTop="24dp" />

        <TextView
            android:id="@+id/tvPleaseWait"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            android:gravity="center"
            android:text="Please wait..."
            android:textColor="@color/text_muted"
            android:textSize="16sp" />

        <Button
            android:id="@+id/btnRetryConnection"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:backgroundTint="@color/blue_primary"
            android:text="Retry Connection"
            android:textColor="@color/card_white"
            android:visibility="gone" />
    </LinearLayout>
</LinearLayout>
''',

    "app/src/main/res/layout/activity_connection_success.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_light">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:gravity="center_horizontal"
        android:orientation="vertical"
        android:padding="22dp">

        <TextView
            android:layout_width="76dp"
            android:layout_height="76dp"
            android:layout_marginTop="12dp"
            android:background="@drawable/bg_button_circle_green"
            android:gravity="center"
            android:text="✓"
            android:textColor="@color/card_white"
            android:textSize="36sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="14dp"
            android:text="Connected!"
            android:textColor="@color/text_dark"
            android:textSize="24sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="4dp"
            android:text="ESP32 is ready"
            android:textColor="@color/text_muted"
            android:textSize="15sp" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:background="@drawable/bg_card_rounded"
            android:orientation="horizontal"
            android:padding="16dp">

            <TextView
                android:id="@+id/tvSuccessMethod"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:text="Wi-Fi"
                android:textColor="@color/text_dark"
                android:textSize="16sp"
                android:textStyle="bold" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Connected"
                android:textColor="@color/green_primary"
                android:textSize="16sp"
                android:textStyle="bold" />
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            android:background="@drawable/bg_card_rounded"
            android:orientation="vertical"
            android:padding="16dp">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="horizontal">

                <TextView
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:text="Battery Level (ESP32)"
                    android:textColor="@color/text_dark"
                    android:textSize="15sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tvSuccessBattery"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="--%"
                    android:textColor="@color/green_primary"
                    android:textSize="18sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <ProgressBar
                android:id="@+id/pbSuccessBattery"
                style="?android:attr/progressBarStyleHorizontal"
                android:layout_width="match_parent"
                android:layout_height="8dp"
                android:layout_marginTop="10dp"
                android:max="100"
                android:progress="0" />
        </LinearLayout>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:text="Now choose your control method:"
            android:textColor="@color/text_dark"
            android:textSize="15sp" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="14dp"
            android:orientation="horizontal">

            <Button
                android:id="@+id/btnGoVoice"
                android:layout_width="0dp"
                android:layout_height="72dp"
                android:layout_marginEnd="6dp"
                android:layout_weight="1"
                android:backgroundTint="@color/green_primary"
                android:text="Voice Control"
                android:textColor="@color/card_white"
                android:textStyle="bold" />

            <Button
                android:id="@+id/btnGoManual"
                android:layout_width="0dp"
                android:layout_height="72dp"
                android:layout_marginStart="6dp"
                android:layout_weight="1"
                android:backgroundTint="@color/purple_primary"
                android:text="Manual Control"
                android:textColor="@color/card_white"
                android:textStyle="bold" />
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            android:orientation="horizontal">

            <Button
                android:id="@+id/btnGoStatus"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginEnd="6dp"
                android:layout_weight="1"
                android:backgroundTint="@color/navy_primary"
                android:text="Robot Status"
                android:textColor="@color/card_white" />

            <Button
                android:id="@+id/btnGoAlerts"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginStart="6dp"
                android:layout_weight="1"
                android:backgroundTint="@color/orange_warn"
                android:text="Notifications (20)"
                android:textColor="@color/card_white" />
        </LinearLayout>
    </LinearLayout>
</ScrollView>
''',

    "app/src/main/res/layout/activity_voice_control.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_light"
    android:orientation="vertical">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:background="@color/navy_primary"
        android:gravity="center_vertical"
        android:paddingHorizontal="12dp">

        <Button
            android:id="@+id/btnVoiceBack"
            android:layout_width="wrap_content"
            android:layout_height="40dp"
            android:backgroundTint="@color/navy_dark"
            android:text="Back"
            android:textColor="@color/card_white"
            android:textSize="12sp" />

        <TextView
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginStart="10dp"
            android:layout_weight="1"
            android:text="Voice Control"
            android:textColor="@color/card_white"
            android:textSize="18sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/tvVoiceLiveBadge"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="● Live"
            android:textColor="@color/green_light"
            android:textSize="13sp"
            android:textStyle="bold" />
    </LinearLayout>

    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:gravity="center_horizontal"
            android:orientation="vertical"
            android:padding="14dp">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:background="@drawable/bg_card_rounded"
                android:orientation="horizontal"
                android:padding="10dp">

                <TextView
                    android:id="@+id/tvVoiceConnStatus"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:text="Conn: Wi-Fi"
                    android:textColor="@color/blue_primary"
                    android:textSize="12sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tvVoiceBattery"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:gravity="center"
                    android:text="Bat: --%"
                    android:textColor="@color/green_primary"
                    android:textSize="12sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tvVoiceDistance"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:gravity="end"
                    android:text="Dist: --"
                    android:textColor="@color/orange_warn"
                    android:textSize="12sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <FrameLayout
                android:id="@+id/videoContainerVoice"
                android:layout_width="match_parent"
                android:layout_height="195dp"
                android:layout_marginTop="10dp"
                android:background="#111827">

                <ImageView
                    android:id="@+id/ivVoiceVideo"
                    android:layout_width="match_parent"
                    android:layout_height="match_parent"
                    android:contentDescription="Live Camera Stream"
                    android:scaleType="centerCrop" />

                <TextView
                    android:id="@+id/tvVoiceRecBadge"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_margin="10dp"
                    android:background="@color/red_danger"
                    android:paddingHorizontal="8dp"
                    android:paddingVertical="3dp"
                    android:text="● REC"
                    android:textColor="@color/card_white"
                    android:textSize="11sp"
                    android:textStyle="bold"
                    android:visibility="gone" />

                <TextView
                    android:id="@+id/tvVoiceVideoPlaceholder"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_gravity="center"
                    android:text="Live Video Inactive — Tap Start Video"
                    android:textColor="@color/card_white"
                    android:textSize="13sp" />
            </FrameLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:orientation="horizontal">

                <Button
                    android:id="@+id/btnVoiceStartVideo"
                    android:layout_width="0dp"
                    android:layout_height="40dp"
                    android:layout_marginEnd="4dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/blue_primary"
                    android:text="Start"
                    android:textColor="@color/card_white"
                    android:textSize="11sp" />

                <Button
                    android:id="@+id/btnVoiceStopVideo"
                    android:layout_width="0dp"
                    android:layout_height="40dp"
                    android:layout_marginHorizontal="2dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/red_danger"
                    android:text="Stop"
                    android:textColor="@color/card_white"
                    android:textSize="11sp" />

                <Button
                    android:id="@+id/btnVoiceHideVideo"
                    android:layout_width="0dp"
                    android:layout_height="40dp"
                    android:layout_marginHorizontal="2dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/purple_primary"
                    android:text="Hide"
                    android:textColor="@color/card_white"
                    android:textSize="11sp" />

                <Button
                    android:id="@+id/btnVoiceRecord"
                    android:layout_width="0dp"
                    android:layout_height="40dp"
                    android:layout_marginHorizontal="2dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/orange_warn"
                    android:text="Rec"
                    android:textColor="@color/card_white"
                    android:textSize="11sp" />

                <Button
                    android:id="@+id/btnVoiceRecordings"
                    android:layout_width="0dp"
                    android:layout_height="40dp"
                    android:layout_marginStart="4dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/navy_primary"
                    android:text="Files"
                    android:textColor="@color/card_white"
                    android:textSize="11sp" />
            </LinearLayout>

            <androidx.appcompat.widget.AppCompatButton
                android:id="@+id/btnMicSpeak"
                android:layout_width="112dp"
                android:layout_height="112dp"
                android:layout_marginTop="16dp"
                android:background="@drawable/bg_button_circle_green"
                android:text="MIC"
                android:textColor="@color/card_white"
                android:textSize="20sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tvVoicePromptHint"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:text="Tap to Speak (English)"
                android:textColor="@color/text_dark"
                android:textSize="15sp"
                android:textStyle="bold" />

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="12dp"
                android:background="@drawable/bg_badge_rounded"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="12dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Recognized Text:"
                    android:textColor="@color/text_muted"
                    android:textSize="12sp" />

                <TextView
                    android:id="@+id/tvRecognizedText"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:gravity="center"
                    android:text="Waiting for voice..."
                    android:textColor="@color/blue_primary"
                    android:textSize="17sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:background="@drawable/bg_card_rounded"
                android:gravity="center"
                android:orientation="horizontal"
                android:padding="12dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Command Sent: "
                    android:textColor="@color/text_dark"
                    android:textSize="15sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tvVoiceCommandSent"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="--"
                    android:textColor="@color/green_primary"
                    android:textSize="16sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="12dp"
                android:orientation="horizontal">

                <Button
                    android:id="@+id/btnVoicePhoto"
                    android:layout_width="0dp"
                    android:layout_height="44dp"
                    android:layout_marginEnd="4dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/blue_primary"
                    android:text="Photo"
                    android:textColor="@color/card_white"
                    android:textSize="12sp" />

                <Button
                    android:id="@+id/btnVoiceStatus"
                    android:layout_width="0dp"
                    android:layout_height="44dp"
                    android:layout_marginHorizontal="4dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/navy_primary"
                    android:text="Status"
                    android:textColor="@color/card_white"
                    android:textSize="12sp" />

                <Button
                    android:id="@+id/btnVoiceAlerts"
                    android:layout_width="0dp"
                    android:layout_height="44dp"
                    android:layout_marginHorizontal="4dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/orange_warn"
                    android:text="Alerts"
                    android:textColor="@color/card_white"
                    android:textSize="12sp" />

                <Button
                    android:id="@+id/btnVoiceEmergency"
                    android:layout_width="0dp"
                    android:layout_height="44dp"
                    android:layout_marginStart="4dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/red_danger"
                    android:text="E-STOP"
                    android:textColor="@color/card_white"
                    android:textSize="12sp"
                    android:textStyle="bold" />
            </LinearLayout>
        </LinearLayout>
    </ScrollView>
</LinearLayout>
''',

    "app/src/main/res/layout/activity_manual_control.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_light"
    android:orientation="vertical">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:background="@color/navy_primary"
        android:gravity="center_vertical"
        android:paddingHorizontal="12dp">

        <Button
            android:id="@+id/btnManualBack"
            android:layout_width="wrap_content"
            android:layout_height="40dp"
            android:backgroundTint="@color/navy_dark"
            android:text="Back"
            android:textColor="@color/card_white"
            android:textSize="12sp" />

        <TextView
            android:id="@+id/tvManualHeaderTitle"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginStart="10dp"
            android:layout_weight="1"
            android:text="Manual Control"
            android:textColor="@color/card_white"
            android:textSize="18sp"
            android:textStyle="bold" />

        <Button
            android:id="@+id/btnManualStatus"
            android:layout_width="wrap_content"
            android:layout_height="40dp"
            android:backgroundTint="@color/blue_primary"
            android:text="Status"
            android:textColor="@color/card_white"
            android:textSize="12sp" />
    </LinearLayout>

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="@color/card_white"
        android:orientation="horizontal"
        android:padding="8dp">

        <Button
            android:id="@+id/btnTabWrite"
            android:layout_width="0dp"
            android:layout_height="44dp"
            android:layout_marginEnd="6dp"
            android:layout_weight="1"
            android:backgroundTint="@color/blue_primary"
            android:text="Write Control"
            android:textColor="@color/card_white"
            android:textStyle="bold" />

        <Button
            android:id="@+id/btnTabRemote"
            android:layout_width="0dp"
            android:layout_height="44dp"
            android:layout_marginStart="6dp"
            android:layout_weight="1"
            android:backgroundTint="@color/purple_primary"
            android:text="Remote Control"
            android:textColor="@color/card_white"
            android:textStyle="bold" />
    </LinearLayout>

    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="14dp">

            <LinearLayout
                android:id="@+id/panelWriteControl"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Type Command (English):"
                    android:textColor="@color/text_dark"
                    android:textSize="16sp"
                    android:textStyle="bold" />

                <EditText
                    android:id="@+id/etWriteCommand"
                    android:layout_width="match_parent"
                    android:layout_height="52dp"
                    android:layout_marginTop="10dp"
                    android:background="@drawable/bg_card_rounded"
                    android:hint="e.g. Move forward robot, Turn neck left"
                    android:inputType="text"
                    android:paddingHorizontal="14dp"
                    android:textColor="@color/text_dark"
                    android:textSize="15sp" />

                <Button
                    android:id="@+id/btnSendWriteCommand"
                    android:layout_width="match_parent"
                    android:layout_height="52dp"
                    android:layout_marginTop="12dp"
                    android:backgroundTint="@color/blue_primary"
                    android:text="Send Command"
                    android:textColor="@color/card_white"
                    android:textSize="16sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="14dp"
                    android:background="@drawable/bg_card_rounded"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="16dp">

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="Command Code:"
                        android:textColor="@color/text_muted"
                        android:textSize="14sp" />

                    <TextView
                        android:id="@+id/tvWriteCommandCode"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="6dp"
                        android:text="--"
                        android:textColor="@color/navy_primary"
                        android:textSize="28sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/bg_badge_rounded"
                    android:padding="12dp">

                    <TextView
                        android:id="@+id/tvWriteSendStatus"
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:gravity="center"
                        android:text="Status: Ready to send"
                        android:textColor="@color/text_dark"
                        android:textSize="14sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="18dp"
                    android:text="All 50 Commands Reference (Tap to fill):"
                    android:textColor="@color/text_dark"
                    android:textSize="14sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:id="@+id/llCommandReferenceList"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="8dp"
                    android:orientation="vertical" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/panelRemoteControl"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:gravity="center_horizontal"
                android:orientation="vertical"
                android:visibility="gone">

                <FrameLayout
                    android:id="@+id/videoContainerRemote"
                    android:layout_width="match_parent"
                    android:layout_height="175dp"
                    android:background="#111827">

                    <ImageView
                        android:id="@+id/ivRemoteVideo"
                        android:layout_width="match_parent"
                        android:layout_height="match_parent"
                        android:contentDescription="Remote Live Video"
                        android:scaleType="centerCrop" />

                    <TextView
                        android:id="@+id/tvRemoteVideoPlaceholder"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_gravity="center"
                        android:text="Live Video (Tap Video On below)"
                        android:textColor="@color/card_white"
                        android:textSize="13sp" />
                </FrameLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:text="Wheel Drive Controls"
                    android:textColor="@color/text_dark"
                    android:textSize="14sp"
                    android:textStyle="bold" />

                <Button
                    android:id="@+id/btnRemoteForward"
                    android:layout_width="76dp"
                    android:layout_height="56dp"
                    android:layout_marginTop="8dp"
                    android:backgroundTint="@color/blue_primary"
                    android:text="▲\nFWD"
                    android:textColor="@color/card_white"
                    android:textSize="11sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:gravity="center"
                    android:orientation="horizontal">

                    <Button
                        android:id="@+id/btnRemoteLeft"
                        android:layout_width="76dp"
                        android:layout_height="56dp"
                        android:backgroundTint="@color/blue_primary"
                        android:text="◀\nLEFT"
                        android:textColor="@color/card_white"
                        android:textSize="11sp"
                        android:textStyle="bold" />

                    <Button
                        android:id="@+id/btnRemoteStop"
                        android:layout_width="76dp"
                        android:layout_height="56dp"
                        android:layout_marginHorizontal="10dp"
                        android:backgroundTint="@color/red_danger"
                        android:text="■\nSTOP"
                        android:textColor="@color/card_white"
                        android:textSize="11sp"
                        android:textStyle="bold" />

                    <Button
                        android:id="@+id/btnRemoteRight"
                        android:layout_width="76dp"
                        android:layout_height="56dp"
                        android:backgroundTint="@color/blue_primary"
                        android:text="▶\nRIGHT"
                        android:textColor="@color/card_white"
                        android:textSize="11sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <Button
                    android:id="@+id/btnRemoteBackward"
                    android:layout_width="76dp"
                    android:layout_height="56dp"
                    android:layout_marginTop="6dp"
                    android:backgroundTint="@color/blue_primary"
                    android:text="▼\nBACK"
                    android:textColor="@color/card_white"
                    android:textSize="11sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tvRemoteMovementStatus"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="10dp"
                    android:background="@drawable/bg_card_rounded"
                    android:gravity="center"
                    android:padding="10dp"
                    android:text="Robot Movement: Ready"
                    android:textColor="@color/text_dark"
                    android:textSize="14sp"
                    android:textStyle="bold" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="14dp"
                    android:text="Head &amp; Neck Servo Controls"
                    android:textColor="@color/text_dark"
                    android:textSize="14sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:orientation="horizontal">

                    <Button
                        android:id="@+id/btnNeckLeft"
                        android:layout_width="0dp"
                        android:layout_height="44dp"
                        android:layout_marginEnd="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/navy_primary"
                        android:text="Neck L"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnNeckCenter"
                        android:layout_width="0dp"
                        android:layout_height="44dp"
                        android:layout_marginHorizontal="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/navy_primary"
                        android:text="Center"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnNeckRight"
                        android:layout_width="0dp"
                        android:layout_height="44dp"
                        android:layout_marginStart="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/navy_primary"
                        android:text="Neck R"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:orientation="horizontal">

                    <Button
                        android:id="@+id/btnNeckUp"
                        android:layout_width="0dp"
                        android:layout_height="44dp"
                        android:layout_marginEnd="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/navy_primary"
                        android:text="Look Up"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnNeckDown"
                        android:layout_width="0dp"
                        android:layout_height="44dp"
                        android:layout_marginHorizontal="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/navy_primary"
                        android:text="Look Dn"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnNeckStop"
                        android:layout_width="0dp"
                        android:layout_height="44dp"
                        android:layout_marginStart="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/orange_warn"
                        android:text="Neck Stop"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />
                </LinearLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="14dp"
                    android:text="Camera, Sensors &amp; Hardware Controls"
                    android:textColor="@color/text_dark"
                    android:textSize="14sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:orientation="horizontal">

                    <Button
                        android:id="@+id/btnRemoteShowVideo"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginEnd="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/blue_primary"
                        android:text="Video On"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnRemoteHideVideo"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginHorizontal="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/purple_primary"
                        android:text="Hide Vid"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnRemotePhoto"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginStart="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/green_primary"
                        android:text="Photo"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:orientation="horizontal">

                    <Button
                        android:id="@+id/btnRemoteAvoidOn"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginEnd="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/green_primary"
                        android:text="Avoid ON"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnRemoteAvoidOff"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginHorizontal="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/orange_warn"
                        android:text="Avoid OFF"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnRemoteDistance"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginStart="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/blue_primary"
                        android:text="Distance"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:orientation="horizontal">

                    <Button
                        android:id="@+id/btnRemoteLightsOn"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginEnd="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/navy_primary"
                        android:text="Lights ON"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnRemoteLightsOff"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginHorizontal="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/text_muted"
                        android:text="Lights OFF"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnRemoteSpeedUp"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginHorizontal="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/blue_primary"
                        android:text="Speed +"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />

                    <Button
                        android:id="@+id/btnRemoteSpeedDown"
                        android:layout_width="0dp"
                        android:layout_height="42dp"
                        android:layout_marginStart="3dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/blue_primary"
                        android:text="Speed -"
                        android:textColor="@color/card_white"
                        android:textSize="11sp" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:orientation="horizontal">

                    <Button
                        android:id="@+id/btnRemoteAlerts"
                        android:layout_width="0dp"
                        android:layout_height="46dp"
                        android:layout_marginEnd="4dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/orange_warn"
                        android:text="Alerts (20)"
                        android:textColor="@color/card_white"
                        android:textSize="12sp" />

                    <Button
                        android:id="@+id/btnRemoteRecordings"
                        android:layout_width="0dp"
                        android:layout_height="46dp"
                        android:layout_marginHorizontal="4dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/navy_primary"
                        android:text="Recordings"
                        android:textColor="@color/card_white"
                        android:textSize="12sp" />

                    <Button
                        android:id="@+id/btnRemoteEmergency"
                        android:layout_width="0dp"
                        android:layout_height="46dp"
                        android:layout_marginStart="4dp"
                        android:layout_weight="1"
                        android:backgroundTint="@color/red_danger"
                        android:text="EMERGENCY"
                        android:textColor="@color/card_white"
                        android:textSize="12sp"
                        android:textStyle="bold" />
                </LinearLayout>
            </LinearLayout>

        </LinearLayout>
    </ScrollView>
</LinearLayout>
''',

    "app/src/main/res/layout/activity_robot_status.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_light"
    android:orientation="vertical">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:background="@color/navy_primary"
        android:gravity="center_vertical"
        android:paddingHorizontal="12dp">

        <Button
            android:id="@+id/btnStatusBack"
            android:layout_width="wrap_content"
            android:layout_height="40dp"
            android:backgroundTint="@color/navy_dark"
            android:text="Back"
            android:textColor="@color/card_white"
            android:textSize="12sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="14dp"
            android:text="Robot Status"
            android:textColor="@color/card_white"
            android:textSize="19sp"
            android:textStyle="bold" />
    </LinearLayout>

    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="16dp">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:background="@drawable/bg_card_rounded"
                android:orientation="vertical"
                android:padding="16dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Robot Status:"
                    android:textColor="@color/text_muted"
                    android:textSize="13sp" />

                <TextView
                    android:id="@+id/tvInfoRobotStatus"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="2dp"
                    android:text="Waiting for ESP32"
                    android:textColor="@color/green_primary"
                    android:textSize="18sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:background="@drawable/bg_card_rounded"
                android:orientation="vertical"
                android:padding="16dp">

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal">

                    <TextView
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:text="Battery Level (Real ESP32):"
                        android:textColor="@color/text_muted"
                        android:textSize="13sp" />

                    <TextView
                        android:id="@+id/tvInfoBattery"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="--%"
                        android:textColor="@color/text_dark"
                        android:textSize="18sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <ProgressBar
                    android:id="@+id/pbInfoBattery"
                    style="?android:attr/progressBarStyleHorizontal"
                    android:layout_width="match_parent"
                    android:layout_height="8dp"
                    android:layout_marginTop="8dp"
                    android:max="100"
                    android:progress="0" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:background="@drawable/bg_card_rounded"
                android:orientation="vertical"
                android:padding="16dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Ultrasonic Sensor Distance:"
                    android:textColor="@color/text_muted"
                    android:textSize="13sp" />

                <TextView
                    android:id="@+id/tvInfoDistance"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="2dp"
                    android:text="--"
                    android:textColor="@color/orange_warn"
                    android:textSize="18sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:background="@drawable/bg_card_rounded"
                android:orientation="vertical"
                android:padding="16dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Connection:"
                    android:textColor="@color/text_muted"
                    android:textSize="13sp" />

                <TextView
                    android:id="@+id/tvInfoConnection"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="2dp"
                    android:text="None"
                    android:textColor="@color/blue_primary"
                    android:textSize="17sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:background="@drawable/bg_card_rounded"
                android:orientation="vertical"
                android:padding="16dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Last Command:"
                    android:textColor="@color/text_muted"
                    android:textSize="13sp" />

                <TextView
                    android:id="@+id/tvInfoLastCommand"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="2dp"
                    android:text="None"
                    android:textColor="@color/text_dark"
                    android:textSize="17sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:background="@drawable/bg_card_rounded"
                android:orientation="vertical"
                android:padding="16dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Video Status:"
                    android:textColor="@color/text_muted"
                    android:textSize="13sp" />

                <TextView
                    android:id="@+id/tvInfoVideoStatus"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="2dp"
                    android:text="Inactive"
                    android:textColor="@color/green_primary"
                    android:textSize="17sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:orientation="horizontal">

                <Button
                    android:id="@+id/btnInfoToggleVideo"
                    android:layout_width="0dp"
                    android:layout_height="48dp"
                    android:layout_marginEnd="6dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/purple_primary"
                    android:text="Hide Video"
                    android:textColor="@color/card_white" />

                <Button
                    android:id="@+id/btnInfoOpenRecordings"
                    android:layout_width="0dp"
                    android:layout_height="48dp"
                    android:layout_marginStart="6dp"
                    android:layout_weight="1"
                    android:backgroundTint="@color/navy_primary"
                    android:text="Open Recordings"
                    android:textColor="@color/card_white" />
            </LinearLayout>

            <Button
                android:id="@+id/btnInfoRefreshTelemetry"
                android:layout_width="match_parent"
                android:layout_height="48dp"
                android:layout_marginTop="10dp"
                android:backgroundTint="@color/blue_primary"
                android:text="Request Battery &amp; Ultrasonic Update (L1 / I1)"
                android:textColor="@color/card_white" />
        </LinearLayout>
    </ScrollView>
</LinearLayout>
''',

    "app/src/main/res/layout/activity_notifications.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_light"
    android:orientation="vertical">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:background="@color/navy_primary"
        android:gravity="center_vertical"
        android:paddingHorizontal="12dp">

        <Button
            android:id="@+id/btnNotifBack"
            android:layout_width="wrap_content"
            android:layout_height="40dp"
            android:backgroundTint="@color/navy_dark"
            android:text="Back"
            android:textColor="@color/card_white"
            android:textSize="12sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="14dp"
            android:text="Notifications (20 Incoming)"
            android:textColor="@color/card_white"
            android:textSize="18sp"
            android:textStyle="bold" />
    </LinearLayout>

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="@color/card_white"
        android:orientation="horizontal"
        android:padding="8dp">

        <Button
            android:id="@+id/btnShowLiveLog"
            android:layout_width="0dp"
            android:layout_height="42dp"
            android:layout_marginEnd="4dp"
            android:layout_weight="1"
            android:backgroundTint="@color/blue_primary"
            android:text="Live Received Log"
            android:textColor="@color/card_white"
            android:textSize="12sp" />

        <Button
            android:id="@+id/btnShowAll20"
            android:layout_width="0dp"
            android:layout_height="42dp"
            android:layout_marginStart="4dp"
            android:layout_weight="1"
            android:backgroundTint="@color/navy_primary"
            android:text="All 20 Protocol Codes"
            android:textColor="@color/card_white"
            android:textSize="12sp" />
    </LinearLayout>

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/rvNotifications"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:padding="12dp" />
</LinearLayout>
''',

    "app/src/main/res/layout/item_notification.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginBottom="8dp"
    android:background="@drawable/bg_card_rounded"
    android:gravity="center_vertical"
    android:orientation="horizontal"
    android:padding="12dp">

    <TextView
        android:id="@+id/tvNotifCode"
        android:layout_width="44dp"
        android:layout_height="32dp"
        android:background="@color/green_primary"
        android:gravity="center"
        android:text="M0"
        android:textColor="@color/card_white"
        android:textSize="13sp"
        android:textStyle="bold" />

    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_marginStart="12dp"
        android:layout_weight="1"
        android:orientation="vertical">

        <TextView
            android:id="@+id/tvNotifTitle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Start Video"
            android:textColor="@color/text_dark"
            android:textSize="15sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/tvNotifDetail"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Details"
            android:textColor="@color/text_muted"
            android:textSize="12sp" />
    </LinearLayout>

    <TextView
        android:id="@+id/tvNotifTime"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="12:00:00"
        android:textColor="@color/text_muted"
        android:textSize="11sp" />
</LinearLayout>
''',

    "app/src/main/res/layout/activity_recordings.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_light"
    android:orientation="vertical">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:background="@color/navy_primary"
        android:gravity="center_vertical"
        android:paddingHorizontal="12dp">

        <Button
            android:id="@+id/btnRecBack"
            android:layout_width="wrap_content"
            android:layout_height="40dp"
            android:backgroundTint="@color/navy_dark"
            android:text="Back"
            android:textColor="@color/card_white"
            android:textSize="12sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="14dp"
            android:text="Saved Photos &amp; Recordings"
            android:textColor="@color/card_white"
            android:textSize="18sp"
            android:textStyle="bold" />
    </LinearLayout>

    <ImageView
        android:id="@+id/ivRecordingPreview"
        android:layout_width="match_parent"
        android:layout_height="200dp"
        android:layout_margin="12dp"
        android:background="#111827"
        android:contentDescription="Recording Preview"
        android:scaleType="fitCenter" />

    <TextView
        android:id="@+id/tvRecEmpty"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:gravity="center"
        android:padding="12dp"
        android:text="No recordings or photos saved yet."
        android:textColor="@color/text_muted"
        android:visibility="gone" />

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/rvRecordings"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:paddingHorizontal="12dp" />
</LinearLayout>
''',

    "app/src/main/res/layout/item_recording.xml": r'''
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginBottom="8dp"
    android:background="@drawable/bg_card_rounded"
    android:gravity="center_vertical"
    android:orientation="horizontal"
    android:padding="12dp">

    <TextView
        android:id="@+id/tvRecordingName"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_weight="1"
        android:text="VID_2026..."
        android:textColor="@color/text_dark"
        android:textSize="14sp"
        android:textStyle="bold" />

    <Button
        android:id="@+id/btnPlayRecording"
        android:layout_width="wrap_content"
        android:layout_height="36dp"
        android:backgroundTint="@color/blue_primary"
        android:text="Open"
        android:textColor="@color/card_white"
        android:textSize="12sp" />
</LinearLayout>
''',

    "app/src/main/java/com/example/robotcontroller/model/RobotCommand.kt": r'''
package com.example.robotcontroller.model

enum class CommandCategory {
    BASIC,
    CONVERSATION,
    NECK,
    CAMERA_VIDEO,
    SENSORS,
    SYSTEM_POWER
}

data class RobotCommand(
    val code: String,
    val name: String,
    val description: String,
    val category: CommandCategory,
    val keywordSets: List<Set<String>>,
    val samplePhrases: List<String>,
    val priorityBoost: Int = 0
)
''',

    "app/src/main/java/com/example/robotcontroller/model/IncomingCommand.kt": r'''
package com.example.robotcontroller.model

enum class IncomingCategory {
    VIDEO_HARDWARE,
    SENSOR_STATUS
}

data class IncomingCommand(
    val code: String,
    val title: String,
    val description: String,
    val category: IncomingCategory,
    val isAlert: Boolean = false
)
''',

    "app/src/main/java/com/example/robotcontroller/model/NotificationItem.kt": r'''
package com.example.robotcontroller.model

data class NotificationItem(
    val code: String,
    val title: String,
    val detail: String,
    val timestamp: String,
    val isAlert: Boolean
)
''',

    "app/src/main/java/com/example/robotcontroller/command/CommandCatalog.kt": r'''
package com.example.robotcontroller.command

import com.example.robotcontroller.model.CommandCategory
import com.example.robotcontroller.model.RobotCommand

object CommandCatalog {

    val allCommands: List<RobotCommand> = listOf(
        RobotCommand("G", "GREETING", "Greet IROBO", CommandCategory.BASIC,
            listOf(setOf("hi"), setOf("hello"), setOf("greetings"), setOf("good", "morning"), setOf("good", "afternoon"), setOf("good", "evening")),
            listOf("Hi robot", "Greetings robot", "Good morning robot", "Good afternoon robot", "Hello robot")),
        RobotCommand("I", "INTRODUCE", "Ask IROBO to introduce itself", CommandCategory.BASIC,
            listOf(setOf("who", "are", "you"), setOf("introduce", "yourself"), setOf("about", "yourself"), setOf("know", "who", "you", "are")),
            listOf("Who are you robot", "Introduce yourself robot", "Tell me about yourself robot", "I want to know who you are robot"), priorityBoost = 1),
        RobotCommand("P", "POWER_OF_ROBOT", "Ask about IROBO capabilities", CommandCategory.BASIC,
            listOf(setOf("what", "can", "you", "do"), setOf("your", "abilities"), setOf("capable", "of"), setOf("tasks", "perform"), setOf("what", "you", "can", "do")),
            listOf("What can you do robot", "What are your abilities robot", "Tell me what you are capable of robot", "What tasks can you perform robot", "Show me what you can do robot")),
        RobotCommand("C", "CREATION_ROBO", "Ask who created IROBO", CommandCategory.BASIC,
            listOf(setOf("created", "you"), setOf("your", "creator"), setOf("built", "you"), setOf("making", "you"), setOf("designed", "you")),
            listOf("Who created you robot", "Who is your creator robot", "Who built you robot", "Who is responsible for making you robot", "Who designed you robot")),
        RobotCommand("F", "FORWARD", "Move robot forward", CommandCategory.BASIC,
            listOf(setOf("move", "forward"), setOf("go", "forward"), setOf("move", "ahead"), setOf("drive", "forward"), setOf("proceed", "forward"), setOf("forward")),
            listOf("Move forward robot", "Go forward robot", "Move ahead robot", "Drive forward robot", "Proceed forward robot")),
        RobotCommand("B", "BACKWARD", "Move robot backward", CommandCategory.BASIC,
            listOf(setOf("move", "backward"), setOf("go", "backward"), setOf("move", "back"), setOf("drive", "backward"), setOf("reverse"), setOf("backward")),
            listOf("Move backward robot", "Go backward robot", "Move back robot", "Drive backward robot", "Reverse robot")),
        RobotCommand("R", "RIGHT", "Turn or move right", CommandCategory.BASIC,
            listOf(setOf("turn", "right"), setOf("move", "right"), setOf("go", "right"), setOf("rotate", "right"), setOf("drive", "right"), setOf("right")),
            listOf("Turn right robot", "Move right robot", "Go right robot", "Rotate right robot", "Drive right robot")),
        RobotCommand("L", "LEFT", "Turn or move left", CommandCategory.BASIC,
            listOf(setOf("turn", "left"), setOf("move", "left"), setOf("go", "left"), setOf("rotate", "left"), setOf("drive", "left"), setOf("left")),
            listOf("Turn left robot", "Move left robot", "Go left robot", "Rotate left robot", "Drive left robot")),
        RobotCommand("S", "STOP", "Stop wheel motors", CommandCategory.BASIC,
            listOf(setOf("stop", "moving"), setOf("remain", "still"), setOf("stop"), setOf("halt"), setOf("freeze")),
            listOf("Stop robot", "Halt robot", "Freeze robot", "Stop moving robot", "Remain still robot")),
        RobotCommand("S1", "STOP_ONE", "Stop specific task (reserved)", CommandCategory.BASIC,
            listOf(setOf("stop", "one"), setOf("halt", "one")),
            listOf("Stop one robot", "Halt one robot", "Activate stop one robot", "Execute stop one robot", "Perform stop one robot"), priorityBoost = 2),

        RobotCommand("A", "THANK_YOU", "Say thank you", CommandCategory.CONVERSATION,
            listOf(setOf("thank", "you"), setOf("thank", "me"), setOf("your", "thanks"), setOf("thank")),
            listOf("Thank you robot", "I want to thank you robot", "Say thank you robot", "Please thank me robot", "Give me your thanks robot")),
        RobotCommand("D", "GOODBYE", "Say goodbye", CommandCategory.CONVERSATION,
            listOf(setOf("goodbye"), setOf("farewell"), setOf("bye")),
            listOf("Goodbye robot", "Say goodbye robot", "I am leaving goodbye robot", "Please say farewell robot", "Tell me goodbye robot")),
        RobotCommand("E", "APOLOGIZE", "Apologize / say sorry", CommandCategory.CONVERSATION,
            listOf(setOf("apologize"), setOf("sorry"), setOf("apology")),
            listOf("Apologize robot", "Say sorry robot", "Please apologize robot", "Tell me you are sorry robot", "Give me an apology robot")),
        RobotCommand("H", "SAY_MY_NAME", "Say robot name", CommandCategory.CONVERSATION,
            listOf(setOf("your", "name"), setOf("say", "name")),
            listOf("Say your name robot", "What is your name robot", "Tell me your name robot", "I want to know your name robot", "Introduce your name robot"), priorityBoost = 2),
        RobotCommand("J", "ASK_HOW_ARE_YOU", "Ask how user is doing", CommandCategory.CONVERSATION,
            listOf(setOf("how", "i", "am"), setOf("how", "i", "feel"), setOf("how", "are", "you"), setOf("my", "wellbeing")),
            listOf("Ask how I am robot", "Ask me how I feel robot", "Please ask how I am doing robot", "Tell me how are you robot", "Ask about my wellbeing robot")),
        RobotCommand("K", "SAY_HELP", "Explain how IROBO helps", CommandCategory.CONVERSATION,
            listOf(setOf("you", "can", "help"), setOf("help", "people"), setOf("what", "help"), setOf("you", "can", "assist"), setOf("help", "you", "offer")),
            listOf("Tell me how you can help robot", "Explain how you help people robot", "What help can you give robot", "Show me how you can assist robot", "Tell me what help you offer robot")),
        RobotCommand("M", "SAY_LOCATION", "Report current location", CommandCategory.CONVERSATION,
            listOf(setOf("your", "location"), setOf("where", "are", "you"), setOf("where", "you", "are")),
            listOf("Tell me your location robot", "Where are you robot", "Say where you are robot", "Show me your location robot", "I want to know where you are robot")),
        RobotCommand("N", "SAY_STATUS", "Speak current status", CommandCategory.CONVERSATION,
            listOf(setOf("your", "status"), setOf("your", "condition"), setOf("how", "are", "you", "functioning"), setOf("current", "state")),
            listOf("Tell me your status robot", "What is your current status robot", "Report your condition robot", "How are you functioning robot", "Explain your current state robot")),
        RobotCommand("O", "SAY_TIME", "Speak current time", CommandCategory.CONVERSATION,
            listOf(setOf("the", "time"), setOf("what", "time"), setOf("current", "time")),
            listOf("Tell me the time robot", "What time is it robot", "Say the current time robot", "Please report the time robot", "I want to know the time robot")),
        RobotCommand("Q", "REPEAT_RESPONSE", "Repeat last audio response", CommandCategory.CONVERSATION,
            listOf(setOf("repeat", "answer"), setOf("say", "that", "again"), setOf("last", "response"), setOf("repeat", "what", "said"), setOf("repeat")),
            listOf("Repeat your answer robot", "Say that again robot", "Repeat your last response robot", "Please repeat what you said robot", "I want you to repeat your answer robot")),

        RobotCommand("T", "NECK_LEFT", "Turn head/neck left", CommandCategory.NECK,
            listOf(setOf("neck", "left"), setOf("head", "left"), setOf("look", "left"), setOf("face", "left")),
            listOf("Turn your neck left robot", "Move your head left robot", "Look to the left robot", "Rotate your neck left robot", "Please face left robot"), priorityBoost = 2),
        RobotCommand("U", "NECK_RIGHT", "Turn head/neck right", CommandCategory.NECK,
            listOf(setOf("neck", "right"), setOf("head", "right"), setOf("look", "right"), setOf("face", "right")),
            listOf("Turn your neck right robot", "Move your head right robot", "Look to the right robot", "Rotate your neck right robot", "Please face right robot"), priorityBoost = 2),
        RobotCommand("V", "NECK_CENTER", "Center head/neck", CommandCategory.NECK,
            listOf(setOf("center", "head"), setOf("neck", "center"), setOf("face", "forward"), setOf("head", "middle"), setOf("look", "straight", "ahead")),
            listOf("Center your head robot", "Return your neck to center robot", "Face forward robot", "Put your head in the middle robot", "Look straight ahead robot"), priorityBoost = 2),
        RobotCommand("W", "NECK_UP", "Tilt head/neck up", CommandCategory.NECK,
            listOf(setOf("look", "up"), setOf("head", "up"), setOf("head", "upward"), setOf("raise", "neck"), setOf("face", "upward")),
            listOf("Look up robot", "Move your head up robot", "Tilt your head upward robot", "Raise your neck robot", "Please face upward robot"), priorityBoost = 2),
        RobotCommand("X", "NECK_DOWN", "Tilt head/neck down", CommandCategory.NECK,
            listOf(setOf("look", "down"), setOf("head", "down"), setOf("head", "downward"), setOf("lower", "neck"), setOf("face", "downward")),
            listOf("Look down robot", "Move your head down robot", "Tilt your head downward robot", "Lower your neck robot", "Please face downward robot"), priorityBoost = 2),
        RobotCommand("Y", "LOOK_AT_PERSON", "Point head toward person", CommandCategory.NECK,
            listOf(setOf("look", "at", "me"), setOf("face", "me"), setOf("head", "toward", "me"), setOf("toward", "person"), setOf("focus", "on", "me")),
            listOf("Look at me robot", "Face me robot", "Turn your head toward me robot", "Look toward the person robot", "Please focus on me robot"), priorityBoost = 2),
        RobotCommand("Z", "NECK_STOP", "Stop neck/head servo movement", CommandCategory.NECK,
            listOf(setOf("stop", "neck"), setOf("stop", "head"), setOf("freeze", "head"), setOf("hold", "head")),
            listOf("Stop your neck robot", "Stop moving your head robot", "Freeze your head robot", "Hold your head position robot", "Stop neck movement robot"), priorityBoost = 3),

        RobotCommand("A1", "SHOW_VIDEO", "Start displaying live video", CommandCategory.CAMERA_VIDEO,
            listOf(setOf("show", "live", "video"), setOf("open", "camera"), setOf("start", "live", "video"), setOf("display", "live", "camera"), setOf("turn", "on", "live", "video"), setOf("show", "video")),
            listOf("Show live video robot", "Open camera robot", "Start live video robot", "Display live camera robot", "Turn on live video robot"), priorityBoost = 2),
        RobotCommand("B1", "HIDE_VIDEO", "Hide live video", CommandCategory.CAMERA_VIDEO,
            listOf(setOf("hide", "live", "video"), setOf("hide", "video"), setOf("close", "camera"), setOf("stop", "displaying", "video"), setOf("turn", "off", "live", "video"), setOf("remove", "camera", "display")),
            listOf("Hide live video robot", "Close camera view robot", "Stop displaying video robot", "Turn off live video robot", "Remove camera display robot"), priorityBoost = 3),
        RobotCommand("C1", "TAKE_PHOTO", "Capture and save photo", CommandCategory.CAMERA_VIDEO,
            listOf(setOf("take", "photo"), setOf("capture", "picture"), setOf("take", "picture"), setOf("photograph"), setOf("capture", "image")),
            listOf("Take a photo robot", "Capture a picture robot", "Take a picture robot", "Photograph this robot", "Capture an image robot")),
        RobotCommand("D1", "START_RECORDING", "Start recording video", CommandCategory.CAMERA_VIDEO,
            listOf(setOf("start", "recording"), setOf("begin", "recording"), setOf("record", "video"), setOf("start", "capturing", "video")),
            listOf("Start recording robot", "Begin video recording robot", "Record a video robot", "Start capturing video robot", "Please begin recording robot"), priorityBoost = 2),
        RobotCommand("E1", "STOP_RECORDING", "Stop recording video", CommandCategory.CAMERA_VIDEO,
            listOf(setOf("stop", "recording"), setOf("end", "recording"), setOf("finish", "recording"), setOf("stop", "capturing", "video")),
            listOf("Stop recording robot", "End video recording robot", "Finish recording robot", "Stop capturing video robot", "Please end the recording robot"), priorityBoost = 3),

        RobotCommand("F1", "OBSTACLE_AVOIDANCE_ON", "Enable obstacle avoidance", CommandCategory.SENSORS,
            listOf(setOf("enable", "obstacle", "avoidance"), setOf("turn", "on", "obstacle", "protection"), setOf("start", "avoiding", "obstacles"), setOf("activate", "obstacle", "avoidance"), setOf("avoid", "obstacles")),
            listOf("Enable obstacle avoidance robot", "Turn on obstacle protection robot", "Start avoiding obstacles robot", "Activate obstacle avoidance robot", "Please avoid obstacles robot"), priorityBoost = 2),
        RobotCommand("G1", "OBSTACLE_AVOIDANCE_OFF", "Disable automatic obstacle avoidance", CommandCategory.SENSORS,
            listOf(setOf("disable", "obstacle", "avoidance"), setOf("turn", "off", "obstacle", "protection"), setOf("stop", "obstacle", "avoidance"), setOf("deactivate", "obstacle", "avoidance"), setOf("disable", "obstacle", "protection")),
            listOf("Disable obstacle avoidance robot", "Turn off obstacle protection robot", "Stop automatic obstacle avoidance robot", "Deactivate obstacle avoidance robot", "Please disable obstacle protection robot"), priorityBoost = 3),
        RobotCommand("H1", "DETECT_OBSTACLE", "Scan sensors for obstacles", CommandCategory.SENSORS,
            listOf(setOf("detect", "obstacles"), setOf("scan", "obstacles"), setOf("check", "obstacles"), setOf("nearby", "obstacles"), setOf("objects", "ahead"), setOf("detect", "obstacle")),
            listOf("Detect obstacles robot", "Scan for obstacles robot", "Check for obstacles robot", "Find nearby obstacles robot", "Search for objects ahead robot")),
        RobotCommand("I1", "CHECK_DISTANCE", "Measure distance via ultrasonic sensor", CommandCategory.SENSORS,
            listOf(setOf("check", "distance"), setOf("measure", "distance"), setOf("how", "far"), setOf("calculate", "distance"), setOf("tell", "distance")),
            listOf("Check the distance robot", "Measure the distance robot", "How far is the object robot", "Calculate the distance robot", "Tell me the distance robot")),
        RobotCommand("J1", "CHECK_SENSORS", "Run diagnostics on sensors", CommandCategory.SENSORS,
            listOf(setOf("check", "sensors"), setOf("test", "sensors"), setOf("inspect", "sensors"), setOf("sensors", "working"), setOf("sensor", "condition")),
            listOf("Check your sensors robot", "Test all sensors robot", "Inspect your sensors robot", "Are your sensors working robot", "Report sensor condition robot")),
        RobotCommand("K1", "REPORT_OBSTACLE", "Report obstacle warning", CommandCategory.SENSORS,
            listOf(setOf("report", "obstacle"), setOf("about", "obstacle"), setOf("warn", "obstacles"), setOf("announce", "obstacle"), setOf("obstacle", "report")),
            listOf("Report the obstacle robot", "Tell me about the obstacle robot", "Warn me about obstacles robot", "Announce any obstacle robot", "Give me an obstacle report robot")),

        RobotCommand("L1", "CHECK_BATTERY", "Check battery level", CommandCategory.SYSTEM_POWER,
            listOf(setOf("check", "battery"), setOf("battery", "level"), setOf("how", "much", "battery"), setOf("battery", "status"), setOf("remaining", "power")),
            listOf("Check your battery robot", "Tell me your battery level robot", "How much battery is left robot", "Report your battery status robot", "Show your remaining power robot")),
        RobotCommand("M1", "CHECK_CONNECTION", "Check Wi-Fi/Bluetooth status", CommandCategory.SYSTEM_POWER,
            listOf(setOf("check", "connection"), setOf("are", "you", "connected"), setOf("connection", "status"), setOf("test", "communication"), setOf("if", "you", "are", "connected")),
            listOf("Check your connection robot", "Are you connected robot", "Report your connection status robot", "Test your communication robot", "Tell me if you are connected robot")),
        RobotCommand("N1", "INCREASE_SPEED", "Increase motor speed", CommandCategory.SYSTEM_POWER,
            listOf(setOf("increase", "speed"), setOf("move", "faster"), setOf("raise", "speed"), setOf("faster"), setOf("speed", "up")),
            listOf("Increase your speed robot", "Move faster robot", "Raise your speed robot", "Make yourself faster robot", "Please speed up robot")),
        RobotCommand("O1", "DECREASE_SPEED", "Decrease motor speed", CommandCategory.SYSTEM_POWER,
            listOf(setOf("decrease", "speed"), setOf("move", "slower"), setOf("reduce", "speed"), setOf("slower"), setOf("slow", "down")),
            listOf("Decrease your speed robot", "Move slower robot", "Reduce your speed robot", "Make yourself slower robot", "Please slow down robot")),
        RobotCommand("P1", "LIGHT_ON", "Turn on robot LED lights", CommandCategory.SYSTEM_POWER,
            listOf(setOf("turn", "on", "lights"), setOf("switch", "on", "lights"), setOf("activate", "lights"), setOf("illuminate"), setOf("light", "up"), setOf("lights", "on")),
            listOf("Turn on your lights robot", "Switch on the lights robot", "Activate your lights robot", "Illuminate your surroundings robot", "Please light up robot"), priorityBoost = 2),
        RobotCommand("Q1", "LIGHT_OFF", "Turn off robot LED lights", CommandCategory.SYSTEM_POWER,
            listOf(setOf("turn", "off", "lights"), setOf("switch", "off", "lights"), setOf("deactivate", "lights"), setOf("stop", "illuminating"), setOf("lights", "off")),
            listOf("Turn off your lights robot", "Switch off the lights robot", "Deactivate your lights robot", "Stop illuminating robot", "Please turn your lights off robot"), priorityBoost = 3),
        RobotCommand("R1", "VOLUME_UP", "Increase speaker volume", CommandCategory.SYSTEM_POWER,
            listOf(setOf("increase", "volume"), setOf("voice", "louder"), setOf("raise", "volume"), setOf("turn", "up", "volume"), setOf("speak", "louder")),
            listOf("Increase your volume robot", "Make your voice louder robot", "Raise the speaker volume robot", "Turn up your volume robot", "Please speak louder robot")),
        RobotCommand("T1", "VOLUME_DOWN", "Decrease speaker volume", CommandCategory.SYSTEM_POWER,
            listOf(setOf("decrease", "volume"), setOf("voice", "quieter"), setOf("lower", "volume"), setOf("turn", "down", "volume"), setOf("speak", "quietly")),
            listOf("Decrease your volume robot", "Make your voice quieter robot", "Lower the speaker volume robot", "Turn down your volume robot", "Please speak more quietly robot")),
        RobotCommand("U1", "RESET_ROBOT", "Safely stop motors and restart ESP32", CommandCategory.SYSTEM_POWER,
            listOf(setOf("reset", "yourself"), setOf("restart", "system"), setOf("reinitialize", "system"), setOf("reboot", "controller"), setOf("restart", "robot"), setOf("reset", "robot")),
            listOf("Reset yourself robot", "Restart your system robot", "Reinitialize your system robot", "Reboot your controller robot", "Please restart robot")),
        RobotCommand("V1", "SLEEP_MODE", "Enter low-power sleep mode", CommandCategory.SYSTEM_POWER,
            listOf(setOf("enter", "sleep", "mode"), setOf("go", "to", "sleep"), setOf("activate", "sleep", "mode"), setOf("put", "yourself", "sleep"), setOf("power", "saving", "mode")),
            listOf("Enter sleep mode robot", "Go to sleep robot", "Activate sleep mode robot", "Put yourself to sleep robot", "Please enter power saving mode robot"), priorityBoost = 2),
        RobotCommand("W1", "WAKE_UP", "Wake IROBO from sleep mode", CommandCategory.SYSTEM_POWER,
            listOf(setOf("wake", "up"), setOf("exit", "sleep", "mode"), setOf("activate", "yourself"), setOf("return", "sleep", "mode"), setOf("wake", "yourself", "up")),
            listOf("Wake up robot", "Exit sleep mode robot", "Activate yourself robot", "Return from sleep mode robot", "Please wake yourself up robot"), priorityBoost = 3),
        RobotCommand("X1", "EMERGENCY_MODE", "Emergency stop immediately", CommandCategory.SYSTEM_POWER,
            listOf(setOf("emergency", "mode"), setOf("emergency", "stop"), setOf("stop", "immediately"), setOf("emergency", "state"), setOf("emergency", "protection"), setOf("emergency")),
            listOf("Activate emergency mode robot", "Emergency stop robot", "Stop immediately robot", "Enter emergency state robot", "Trigger emergency protection robot"), priorityBoost = 4)
    )

    fun findByCode(code: String): RobotCommand? =
        allCommands.firstOrNull { it.code.equals(code.trim(), ignoreCase = true) }
}
''',

    "app/src/main/java/com/example/robotcontroller/command/CommandEncoder.kt": r'''
package com.example.robotcontroller.command

import com.example.robotcontroller.model.RobotCommand

sealed class EncodeResult {
    data class Matched(val command: RobotCommand) : EncodeResult()
    data object NotFullCommand : EncodeResult()
}

object CommandEncoder {

    fun encodeFromText(rawInput: String): EncodeResult {
        val cleaned = normalize(rawInput)
        if (cleaned.isEmpty()) return EncodeResult.NotFullCommand

        // Manual entry may send an explicitly typed command code.
        CommandCatalog.findByCode(rawInput.trim())?.let {
            return EncodeResult.Matched(it)
        }

        // Voice/text commands must match one complete approved phrase.
        val match = CommandCatalog.allCommands.firstOrNull { command ->
            command.samplePhrases.any { phrase -> normalize(phrase) == cleaned }
        }
        return if (match != null) EncodeResult.Matched(match)
        else EncodeResult.NotFullCommand
    }

    private fun normalize(text: String): String =
        text.lowercase()
            .replace(Regex("[^\\p{L}\\p{N}\\s]"), " ")
            .trim()
            .replace(Regex("\\s+"), " ")
}
''',

    "app/src/main/java/com/example/robotcontroller/command/CommandSender.kt": r'''
package com.example.robotcontroller.command

import com.example.robotcontroller.connection.ConnectionManager
import com.example.robotcontroller.model.RobotCommand
import com.example.robotcontroller.state.RobotStatusManager

object CommandSender {

    fun sendCommand(command: RobotCommand, onResult: (Boolean, String) -> Unit) {
        if (!ConnectionManager.isConnected()) {
            onResult(false, "Not connected to ESP32")
            return
        }

        ConnectionManager.sendRaw(command.code) { success, message ->
            if (success) {
                RobotStatusManager.updateLastCommand(command.code, command.name)
            }
            onResult(success, message)
        }
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/command/IncomingCommandProtocol.kt": r'''
package com.example.robotcontroller.command

import com.example.robotcontroller.model.IncomingCategory
import com.example.robotcontroller.model.IncomingCommand

object IncomingCommandProtocol {

    val allIncoming: List<IncomingCommand> = listOf(
        IncomingCommand("M0", "Start Video", "ESP32 requested or confirmed live video start", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M1", "Stop Video", "ESP32 stopped live video stream", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M2", "Show Battery", "ESP32 sent battery update / show battery", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M3", "Hide Video", "ESP32 requested hiding live video display", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M4", "Open Recordings", "ESP32 requested opening saved recordings", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M5", "Video Stream Ready", "ESP32-CAM live video stream is online", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M6", "Photo Captured", "Camera captured a snapshot successfully", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M7", "Recording Started", "Video recording started on robot/app", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M8", "Recording Stopped", "Video recording stopped and saved", IncomingCategory.VIDEO_HARDWARE),
        IncomingCommand("M9", "Camera Error", "ESP32-CAM connection or sensor error", IncomingCategory.VIDEO_HARDWARE, isAlert = true),

        IncomingCommand("N0", "Robot Speaking", "DFPlayer Mini is playing voice response", IncomingCategory.SENSOR_STATUS),
        IncomingCommand("N1", "Robot Ready", "ESP32 initialized and ready for commands", IncomingCategory.SENSOR_STATUS),
        IncomingCommand("N2", "Obstacle Detected", "Ultrasonic sensor detected an obstacle ahead!", IncomingCategory.SENSOR_STATUS, isAlert = true),
        IncomingCommand("N3", "Low Battery", "Robot battery level is critically low!", IncomingCategory.SENSOR_STATUS, isAlert = true),
        IncomingCommand("N4", "Connection Lost", "Communication link interrupted or unstable", IncomingCategory.SENSOR_STATUS, isAlert = true),
        IncomingCommand("N5", "Ultrasonic Distance", "Ultrasonic sensor distance measurement update", IncomingCategory.SENSOR_STATUS),
        IncomingCommand("N6", "Path Clear", "Ultrasonic sensor reports clear path ahead", IncomingCategory.SENSOR_STATUS),
        IncomingCommand("N7", "Sensors OK", "All ultrasonic and safety sensors passed check", IncomingCategory.SENSOR_STATUS),
        IncomingCommand("N8", "Sleep Mode Active", "IROBO entered low-power sleep mode", IncomingCategory.SENSOR_STATUS),
        IncomingCommand("N9", "Emergency Stop Active", "Emergency safety interlock triggered!", IncomingCategory.SENSOR_STATUS, isAlert = true)
    )

    fun findByCode(code: String): IncomingCommand? =
        allIncoming.firstOrNull { it.code.equals(code.trim(), ignoreCase = true) }
}
''',

    "app/src/main/java/com/example/robotcontroller/command/IncomingCommandReceiver.kt": r'''
package com.example.robotcontroller.command

object IncomingCommandReceiver {
    fun onRawMessageReceived(rawLine: String) {
        val cleaned = rawLine.trim()
        if (cleaned.isEmpty()) return
        CommandDispatcher.dispatch(cleaned)
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/command/CommandDispatcher.kt": r'''
package com.example.robotcontroller.command

import com.example.robotcontroller.state.RobotStatusManager
import com.example.robotcontroller.video.VideoManager

object CommandDispatcher {

    fun dispatch(rawPayload: String) {
        val parts = rawPayload.split(":", limit = 2)
        val code = parts[0].trim().uppercase()
        val value = if (parts.size > 1) parts[1].trim() else null

        when (code) {
            "BAT" -> {
                val pct = value?.filter { it.isDigit() }?.toIntOrNull()
                if (pct != null) RobotStatusManager.updateBattery(pct)
                RobotStatusManager.addNotification("M2", "Battery Update", "Battery level: ${pct ?: "--"}%", false)
                return
            }
            "DIST" -> {
                if (!value.isNullOrEmpty()) {
                    RobotStatusManager.updateUltrasonicDistance(value)
                    RobotStatusManager.addNotification("N5", "Ultrasonic Sensor", "Distance: $value", false)
                }
                return
            }
            "STAT" -> {
                if (!value.isNullOrEmpty()) RobotStatusManager.updateRobotStatus(value)
                return
            }
        }

        val definition = IncomingCommandProtocol.findByCode(code)
        val title = definition?.title ?: "ESP32 Message ($code)"
        val detail = if (!value.isNullOrEmpty()) "${definition?.description ?: code} — $value" else (definition?.description ?: rawPayload)
        val isAlert = definition?.isAlert ?: false

        when (code) {
            "M0" -> {
                RobotStatusManager.updateVideoVisible(true)
                RobotStatusManager.updateVideoStatus("Active (Started by ESP32)")
                VideoManager.startStream(RobotStatusManager.streamUrl.value)
            }
            "M1" -> {
                VideoManager.stopStream()
                RobotStatusManager.updateVideoStatus("Stopped")
            }
            "M2" -> {
                val pct = value?.filter { it.isDigit() }?.toIntOrNull()
                if (pct != null) RobotStatusManager.updateBattery(pct)
            }
            "M3" -> {
                RobotStatusManager.updateVideoVisible(false)
                RobotStatusManager.updateVideoStatus("Hidden")
            }
            "M4" -> RobotStatusManager.triggerOpenRecordingsEvent()
            "M5" -> RobotStatusManager.updateVideoStatus("Stream Ready")
            "M7" -> RobotStatusManager.updateVideoStatus("Recording...")
            "M8" -> RobotStatusManager.updateVideoStatus("Recording Saved")
            "M9" -> RobotStatusManager.updateVideoStatus("Camera Error")
            "N0" -> RobotStatusManager.updateRobotStatus("Speaking")
            "N1" -> RobotStatusManager.updateRobotStatus("Ready")
            "N2" -> {
                RobotStatusManager.updateRobotStatus("Obstacle Detected!")
                if (!value.isNullOrEmpty()) RobotStatusManager.updateUltrasonicDistance(value)
            }
            "N3" -> {
                val pct = value?.filter { it.isDigit() }?.toIntOrNull()
                if (pct != null) RobotStatusManager.updateBattery(pct)
                RobotStatusManager.updateRobotStatus("Low Battery Warning")
            }
            "N4" -> RobotStatusManager.updateRobotStatus("Connection Lost")
            "N5" -> if (!value.isNullOrEmpty()) RobotStatusManager.updateUltrasonicDistance(value)
            "N6" -> RobotStatusManager.updateRobotStatus("Path Clear")
            "N7" -> RobotStatusManager.updateRobotStatus("Sensors OK")
            "N8" -> RobotStatusManager.updateRobotStatus("Sleep Mode")
            "N9" -> RobotStatusManager.updateRobotStatus("EMERGENCY STOP")
        }

        RobotStatusManager.addNotification(code, title, detail, isAlert)
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/state/RobotStatusManager.kt": r'''
package com.example.robotcontroller.state

import com.example.robotcontroller.model.NotificationItem
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharedFlow
import kotlinx.coroutines.flow.StateFlow
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

enum class ConnectionState {
    NOT_CONNECTED,
    CONNECTING,
    CONNECTED
}

enum class ConnectionType {
    NONE,
    WIFI,
    BLUETOOTH
}

object RobotStatusManager {
    private val _connectionState = MutableStateFlow(ConnectionState.NOT_CONNECTED)
    val connectionState: StateFlow<ConnectionState> = _connectionState

    private val _connectionType = MutableStateFlow(ConnectionType.NONE)
    val connectionType: StateFlow<ConnectionType> = _connectionType

    private val _esp32Ip = MutableStateFlow("192.168.4.1")
    val esp32Ip: StateFlow<String> = _esp32Ip

    private val _esp32Port = MutableStateFlow(80)
    val esp32Port: StateFlow<Int> = _esp32Port

    private val _streamUrl = MutableStateFlow("http://192.168.4.1:81/stream")
    val streamUrl: StateFlow<String> = _streamUrl

    private val _bluetoothAddress = MutableStateFlow("")
    val bluetoothAddress: StateFlow<String> = _bluetoothAddress

    private val _batteryLevel = MutableStateFlow<Int?>(null)
    val batteryLevel: StateFlow<Int?> = _batteryLevel

    private val _ultrasonicDistance = MutableStateFlow("--")
    val ultrasonicDistance: StateFlow<String> = _ultrasonicDistance

    private val _robotStatus = MutableStateFlow("Waiting for ESP32")
    val robotStatus: StateFlow<String> = _robotStatus

    private val _lastCommand = MutableStateFlow("None")
    val lastCommand: StateFlow<String> = _lastCommand

    private val _videoStatus = MutableStateFlow("Inactive")
    val videoStatus: StateFlow<String> = _videoStatus

    private val _isVideoVisible = MutableStateFlow(true)
    val isVideoVisible: StateFlow<Boolean> = _isVideoVisible

    private val _notifications = MutableStateFlow<List<NotificationItem>>(emptyList())
    val notifications: StateFlow<List<NotificationItem>> = _notifications

    private val _openRecordingsEvent = MutableSharedFlow<Unit>(extraBufferCapacity = 1)
    val openRecordingsEvent: SharedFlow<Unit> = _openRecordingsEvent

    fun setConnectionConfigWifi(ip: String, port: Int, streamUrl: String) {
        _esp32Ip.value = ip
        _esp32Port.value = port
        _streamUrl.value = streamUrl
        _connectionType.value = ConnectionType.WIFI
    }

    fun setConnectionConfigBluetooth(address: String) {
        _bluetoothAddress.value = address
        _connectionType.value = ConnectionType.BLUETOOTH
    }

    fun updateConnectionState(state: ConnectionState) {
        _connectionState.value = state
        if (state == ConnectionState.CONNECTED) {
            _robotStatus.value = "Connected & Ready"
        } else if (state == ConnectionState.NOT_CONNECTED) {
            _robotStatus.value = "Disconnected"
        }
    }

    fun updateBattery(percent: Int) {
        _batteryLevel.value = percent.coerceIn(0, 100)
    }

    fun updateUltrasonicDistance(distance: String) {
        _ultrasonicDistance.value = distance
    }

    fun updateRobotStatus(status: String) {
        _robotStatus.value = status
    }

    fun updateLastCommand(code: String, name: String) {
        _lastCommand.value = "$code ($name)"
        when (code) {
            "F" -> _robotStatus.value = "Moving Forward"
            "B" -> _robotStatus.value = "Moving Backward"
            "L" -> _robotStatus.value = "Turning Left"
            "R" -> _robotStatus.value = "Turning Right"
            "S" -> _robotStatus.value = "Stopped"
            "X1" -> _robotStatus.value = "EMERGENCY STOP"
            "V1" -> _robotStatus.value = "Sleep Mode"
            "W1" -> _robotStatus.value = "Awake / Ready"
        }
    }

    fun updateVideoStatus(status: String) {
        _videoStatus.value = status
    }

    fun updateVideoVisible(visible: Boolean) {
        _isVideoVisible.value = visible
    }

    fun triggerOpenRecordingsEvent() {
        _openRecordingsEvent.tryEmit(Unit)
    }

    fun addNotification(code: String, title: String, detail: String, isAlert: Boolean) {
        val time = SimpleDateFormat("HH:mm:ss", Locale.getDefault()).format(Date())
        val item = NotificationItem(code, title, detail, time, isAlert)
        _notifications.value = listOf(item) + _notifications.value.take(99)
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/connection/ConnectionManager.kt": r'''
package com.example.robotcontroller.connection

import android.annotation.SuppressLint
import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothSocket
import android.content.Context
import com.example.robotcontroller.command.IncomingCommandReceiver
import com.example.robotcontroller.state.ConnectionState
import com.example.robotcontroller.state.ConnectionType
import com.example.robotcontroller.state.RobotStatusManager
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.BufferedReader
import java.io.InputStreamReader
import java.io.OutputStream
import java.net.InetSocketAddress
import java.net.Socket
import java.util.UUID

object ConnectionManager {

    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private val SPP_UUID: UUID = UUID.fromString("00001101-0000-1000-8000-00805F9B34FB")

    private var wifiSocket: Socket? = null
    private var btSocket: BluetoothSocket? = null
    private var outputStream: OutputStream? = null
    private var readerJob: Job? = null

    fun isConnected(): Boolean =
        RobotStatusManager.connectionState.value == ConnectionState.CONNECTED

    fun connectWifi(ip: String, port: Int, onResult: (Boolean, String) -> Unit) {
        disconnect()
        RobotStatusManager.updateConnectionState(ConnectionState.CONNECTING)

        scope.launch {
            try {
                val socket = Socket()
                socket.connect(InetSocketAddress(ip, port), 5000)
                wifiSocket = socket
                outputStream = socket.getOutputStream()

                RobotStatusManager.updateConnectionState(ConnectionState.CONNECTED)
                startReading(BufferedReader(InputStreamReader(socket.getInputStream())))

                withContext(Dispatchers.Main) {
                    onResult(true, "Connected to ESP32 via Wi-Fi ($ip:$port)")
                }
            } catch (e: Exception) {
                RobotStatusManager.updateConnectionState(ConnectionState.NOT_CONNECTED)
                withContext(Dispatchers.Main) {
                    onResult(false, "Wi-Fi connection failed: ${e.message ?: "Check IP/Port"}")
                }
            }
        }
    }

    @SuppressLint("MissingPermission")
    fun connectBluetooth(context: Context, macAddress: String, onResult: (Boolean, String) -> Unit) {
        disconnect()
        RobotStatusManager.updateConnectionState(ConnectionState.CONNECTING)

        scope.launch {
            try {
                val btManager = context.getSystemService(Context.BLUETOOTH_SERVICE) as BluetoothManager
                val adapter: BluetoothAdapter? = btManager.adapter
                if (adapter == null || !adapter.isEnabled) {
                    throw IllegalStateException("Bluetooth is turned off")
                }

                val device = adapter.getRemoteDevice(macAddress)
                val socket = device.createRfcommSocketToServiceRecord(SPP_UUID)
                adapter.cancelDiscovery()
                socket.connect()

                btSocket = socket
                outputStream = socket.outputStream

                RobotStatusManager.updateConnectionState(ConnectionState.CONNECTED)
                startReading(BufferedReader(InputStreamReader(socket.inputStream)))

                withContext(Dispatchers.Main) {
                    onResult(true, "Connected to ESP32 via Bluetooth")
                }
            } catch (e: Exception) {
                RobotStatusManager.updateConnectionState(ConnectionState.NOT_CONNECTED)
                withContext(Dispatchers.Main) {
                    onResult(false, "Bluetooth connection failed: ${e.message ?: "Unknown error"}")
                }
            }
        }
    }

    private fun startReading(reader: BufferedReader) {
        readerJob?.cancel()
        readerJob = scope.launch {
            try {
                while (true) {
                    val line = reader.readLine() ?: break
                    withContext(Dispatchers.Main) {
                        IncomingCommandReceiver.onRawMessageReceived(line)
                    }
                }
            } catch (_: Exception) {
            } finally {
                withContext(Dispatchers.Main) {
                    if (RobotStatusManager.connectionState.value == ConnectionState.CONNECTED) {
                        RobotStatusManager.updateConnectionState(ConnectionState.NOT_CONNECTED)
                        IncomingCommandReceiver.onRawMessageReceived("N4")
                    }
                }
            }
        }
    }

    fun sendRaw(commandCode: String, onResult: (Boolean, String) -> Unit) {
        val stream = outputStream
        if (stream == null || !isConnected()) {
            onResult(false, "No active connection")
            return
        }

        scope.launch {
            try {
                val bytes = (commandCode + "\n").toByteArray(Charsets.UTF_8)
                stream.write(bytes)
                stream.flush()
                withContext(Dispatchers.Main) {
                    onResult(true, "Command $commandCode sent!")
                }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) {
                    RobotStatusManager.updateConnectionState(ConnectionState.NOT_CONNECTED)
                    IncomingCommandReceiver.onRawMessageReceived("N4")
                    onResult(false, "Send failed: ${e.message}")
                }
            }
        }
    }

    fun disconnect() {
        readerJob?.cancel()
        try { outputStream?.close() } catch (_: Exception) {}
        try { wifiSocket?.close() } catch (_: Exception) {}
        try { btSocket?.close() } catch (_: Exception) {}
        outputStream = null
        wifiSocket = null
        btSocket = null
        if (RobotStatusManager.connectionType.value != ConnectionType.NONE) {
            RobotStatusManager.updateConnectionState(ConnectionState.NOT_CONNECTED)
        }
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/voice/VoiceRecognitionManager.kt": r'''
package com.example.robotcontroller.voice

import android.content.Context
import android.content.Intent
import android.os.Bundle
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer

class VoiceRecognitionManager(
    private val context: Context,
    private val onReady: () -> Unit,
    private val onResultText: (String) -> Unit,
    private val onErrorMessage: (String) -> Unit
) {
    private var speechRecognizer: SpeechRecognizer? = null

    fun startListening() {
        if (!SpeechRecognizer.isRecognitionAvailable(context)) {
            onErrorMessage("Speech recognition is not available on this device")
            return
        }

        destroy()
        speechRecognizer = SpeechRecognizer.createSpeechRecognizer(context).apply {
            setRecognitionListener(object : RecognitionListener {
                override fun onReadyForSpeech(params: Bundle?) = onReady()
                override fun onBeginningOfSpeech() {}
                override fun onRmsChanged(rmsdB: Float) {}
                override fun onBufferReceived(buffer: ByteArray?) {}
                override fun onEndOfSpeech() {}

                override fun onError(error: Int) {
                    val msg = when (error) {
                        SpeechRecognizer.ERROR_NO_MATCH -> "Could not understand speech. Try again."
                        SpeechRecognizer.ERROR_SPEECH_TIMEOUT -> "No speech detected."
                        SpeechRecognizer.ERROR_AUDIO -> "Audio recording error."
                        SpeechRecognizer.ERROR_NETWORK -> "Network error during recognition."
                        SpeechRecognizer.ERROR_INSUFFICIENT_PERMISSIONS -> "Microphone permission required."
                        else -> "Speech error ($error)"
                    }
                    onErrorMessage(msg)
                }

                override fun onResults(results: Bundle?) {
                    val matches = results?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
                    val text = matches?.firstOrNull().orEmpty()
                    if (text.isNotEmpty()) {
                        onResultText(text)
                    } else {
                        onErrorMessage("No speech recognized")
                    }
                }

                override fun onPartialResults(partialResults: Bundle?) {}
                override fun onEvent(eventType: Int, params: Bundle?) {}
            })
        }

        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            putExtra(RecognizerIntent.EXTRA_LANGUAGE, "rw-RW")
            putExtra(RecognizerIntent.EXTRA_PROMPT, "Vuga itegeko rya IROBO")
        }
        speechRecognizer?.startListening(intent)
    }

    fun stopListening() {
        speechRecognizer?.stopListening()
    }

    fun destroy() {
        speechRecognizer?.destroy()
        speechRecognizer = null
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/video/VideoManager.kt": r'''
package com.example.robotcontroller.video

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import com.example.robotcontroller.state.RobotStatusManager
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.FileOutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

object VideoManager {

    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private var streamJob: Job? = null

    private val _currentFrame = MutableStateFlow<Bitmap?>(null)
    val currentFrame: StateFlow<Bitmap?> = _currentFrame

    private val _isStreaming = MutableStateFlow(false)
    val isStreaming: StateFlow<Boolean> = _isStreaming

    private val _isRecording = MutableStateFlow(false)
    val isRecording: StateFlow<Boolean> = _isRecording

    private var recordingDir: File? = null
    private var frameCounter = 0

    fun getRecordingsRoot(context: Context): File {
        val dir = File(context.filesDir, "irobo_recordings")
        if (!dir.exists()) dir.mkdirs()
        return dir
    }

    fun startStream(streamUrl: String) {
        if (_isStreaming.value) return
        _isStreaming.value = true
        RobotStatusManager.updateVideoStatus("Connecting stream...")

        streamJob = scope.launch {
            var connection: HttpURLConnection? = null
            try {
                val url = URL(streamUrl)
                connection = (url.openConnection() as HttpURLConnection).apply {
                    connectTimeout = 5000
                    readTimeout = 5000
                    doInput = true
                    connect()
                }

                RobotStatusManager.updateVideoStatus("Active")
                val input = connection.inputStream
                val buffer = ByteArrayOutputStream()
                var prevByte = -1
                var capturing = false

                while (isActive && _isStreaming.value) {
                    val b = input.read()
                    if (b == -1) break

                    if (!capturing) {
                        if (prevByte == 0xFF && b == 0xD8) {
                            buffer.reset()
                            buffer.write(0xFF)
                            buffer.write(0xD8)
                            capturing = true
                        }
                    } else {
                        buffer.write(b)
                        if (prevByte == 0xFF && b == 0xD9) {
                            val jpegBytes = buffer.toByteArray()
                            val bitmap = BitmapFactory.decodeByteArray(jpegBytes, 0, jpegBytes.size)
                            if (bitmap != null) {
                                _currentFrame.value = bitmap
                                if (_isRecording.value) {
                                    saveRecordingFrame(jpegBytes)
                                }
                            }
                            capturing = false
                        }
                    }
                    prevByte = b
                }
            } catch (_: Exception) {
                RobotStatusManager.updateVideoStatus("Stream Unavailable")
            } finally {
                connection?.disconnect()
                _isStreaming.value = false
                if (RobotStatusManager.videoStatus.value == "Active") {
                    RobotStatusManager.updateVideoStatus("Stopped")
                }
            }
        }
    }

    fun stopStream() {
        stopRecording()
        _isStreaming.value = false
        streamJob?.cancel()
        streamJob = null
        RobotStatusManager.updateVideoStatus("Stopped")
    }

    fun takePhoto(context: Context): String? {
        val bmp = _currentFrame.value ?: return null
        val stamp = SimpleDateFormat("yyyyMMdd_HHmmss", Locale.getDefault()).format(Date())
        val file = File(getRecordingsRoot(context), "PHOTO_$stamp.jpg")
        FileOutputStream(file).use { out ->
            bmp.compress(Bitmap.CompressFormat.JPEG, 92, out)
        }
        return file.name
    }

    fun startRecording(context: Context): Boolean {
        if (_isRecording.value) return true
        val stamp = SimpleDateFormat("yyyyMMdd_HHmmss", Locale.getDefault()).format(Date())
        val folder = File(getRecordingsRoot(context), "VID_$stamp")
        if (!folder.exists()) folder.mkdirs()
        recordingDir = folder
        frameCounter = 0
        _isRecording.value = true
        RobotStatusManager.updateVideoStatus("Recording...")
        return true
    }

    fun stopRecording(): String? {
        if (!_isRecording.value) return null
        _isRecording.value = false
        val name = recordingDir?.name
        recordingDir = null
        RobotStatusManager.updateVideoStatus(if (_isStreaming.value) "Active" else "Stopped")
        return name
    }

    private fun saveRecordingFrame(jpegBytes: ByteArray) {
        val dir = recordingDir ?: return
        frameCounter++
        val file = File(dir, "frame_${String.format(Locale.US, "%05d", frameCounter)}.jpg")
        try {
            FileOutputStream(file).use { it.write(jpegBytes) }
        } catch (_: Exception) {}
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/ui/HomeActivity.kt": r'''
package com.example.robotcontroller.ui

import android.Manifest
import android.annotation.SuppressLint
import android.bluetooth.BluetoothManager
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import androidx.lifecycle.lifecycleScope
import com.example.robotcontroller.R
import com.example.robotcontroller.state.ConnectionState
import com.example.robotcontroller.state.ConnectionType
import com.example.robotcontroller.state.RobotStatusManager
import kotlinx.coroutines.launch

class HomeActivity : AppCompatActivity() {

    private lateinit var tvWifiStatus: TextView
    private lateinit var tvBluetoothStatus: TextView
    private lateinit var tvConnectNotice: TextView

    private val btPermissionLauncher = registerForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { grants ->
        if (grants.values.all { it }) {
            showBluetoothPickerDialog()
        } else {
            Toast.makeText(this, "Bluetooth permissions are required", Toast.LENGTH_SHORT).show()
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_home)

        tvWifiStatus = findViewById(R.id.tvWifiStatus)
        tvBluetoothStatus = findViewById(R.id.tvBluetoothStatus)
        tvConnectNotice = findViewById(R.id.tvConnectNotice)

        findViewById<LinearLayout>(R.id.btnWifi).setOnClickListener {
            showWifiConfigDialog()
        }

        findViewById<LinearLayout>(R.id.btnBluetooth).setOnClickListener {
            checkBluetoothPermissionsAndPick()
        }

        findViewById<LinearLayout>(R.id.btnVoiceController).setOnClickListener {
            if (RobotStatusManager.connectionState.value == ConnectionState.CONNECTED) {
                startActivity(Intent(this, VoiceControlActivity::class.java))
            } else {
                Toast.makeText(this, "Please connect to ESP32 first!", Toast.LENGTH_SHORT).show()
            }
        }

        findViewById<LinearLayout>(R.id.btnManualControl).setOnClickListener {
            if (RobotStatusManager.connectionState.value == ConnectionState.CONNECTED) {
                startActivity(Intent(this, ManualControlActivity::class.java))
            } else {
                Toast.makeText(this, "Please connect to ESP32 first!", Toast.LENGTH_SHORT).show()
            }
        }

        observeState()
    }

    private fun observeState() {
        lifecycleScope.launch {
            RobotStatusManager.connectionState.collect { state ->
                val type = RobotStatusManager.connectionType.value
                tvWifiStatus.text = when {
                    type == ConnectionType.WIFI && state == ConnectionState.CONNECTED -> "Connected"
                    type == ConnectionType.WIFI && state == ConnectionState.CONNECTING -> "Connecting..."
                    else -> "Not Connected"
                }
                tvBluetoothStatus.text = when {
                    type == ConnectionType.BLUETOOTH && state == ConnectionState.CONNECTED -> "Connected"
                    type == ConnectionType.BLUETOOTH && state == ConnectionState.CONNECTING -> "Connecting..."
                    else -> "Not Connected"
                }
                tvConnectNotice.text = if (state == ConnectionState.CONNECTED) {
                    "✓ Connected to ESP32 — Ready to Control"
                } else {
                    "ⓘ First connect to ESP32 via Wi-Fi or Bluetooth"
                }
            }
        }
    }

    private fun showWifiConfigDialog() {
        val container = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(48, 24, 48, 12)
        }
        val etIp = EditText(this).apply {
            hint = "ESP32 IP Address"
            setText(RobotStatusManager.esp32Ip.value)
        }
        val etPort = EditText(this).apply {
            hint = "Command TCP Port"
            setText(RobotStatusManager.esp32Port.value.toString())
        }
        val etStream = EditText(this).apply {
            hint = "Live Video Stream URL"
            setText(RobotStatusManager.streamUrl.value)
        }
        container.addView(etIp)
        container.addView(etPort)
        container.addView(etStream)

        AlertDialog.Builder(this)
            .setTitle("Connect ESP32 via Wi-Fi")
            .setView(container)
            .setPositiveButton("Connect") { _, _ ->
                val ip = etIp.text.toString().trim()
                val port = etPort.text.toString().trim().toIntOrNull() ?: 80
                val stream = etStream.text.toString().trim()
                RobotStatusManager.setConnectionConfigWifi(ip, port, stream)
                startActivity(Intent(this, ConnectingActivity::class.java))
            }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun checkBluetoothPermissionsAndPick() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            val needed = arrayOf(
                Manifest.permission.BLUETOOTH_CONNECT,
                Manifest.permission.BLUETOOTH_SCAN
            )
            val missing = needed.filter {
                ContextCompat.checkSelfPermission(this, it) != PackageManager.PERMISSION_GRANTED
            }
            if (missing.isNotEmpty()) {
                btPermissionLauncher.launch(missing.toTypedArray())
                return
            }
        }
        showBluetoothPickerDialog()
    }

    @SuppressLint("MissingPermission")
    private fun showBluetoothPickerDialog() {
        val btManager = getSystemService(Context.BLUETOOTH_SERVICE) as BluetoothManager
        val adapter = btManager.adapter
        if (adapter == null || !adapter.isEnabled) {
            Toast.makeText(this, "Please turn ON Bluetooth first", Toast.LENGTH_SHORT).show()
            return
        }

        val paired = adapter.bondedDevices.toList()
        if (paired.isEmpty()) {
            Toast.makeText(this, "No paired Bluetooth devices found. Pair ESP32 in Settings.", Toast.LENGTH_LONG).show()
            return
        }

        val labels = paired.map { "${it.name ?: "Unknown"} (${it.address})" }.toTypedArray()
        AlertDialog.Builder(this)
            .setTitle("Select Paired ESP32 Bluetooth")
            .setItems(labels) { _, idx ->
                val device = paired[idx]
                RobotStatusManager.setConnectionConfigBluetooth(device.address)
                startActivity(Intent(this, ConnectingActivity::class.java))
            }
            .setNegativeButton("Cancel", null)
            .show()
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/ui/ConnectingActivity.kt": r'''
package com.example.robotcontroller.ui

import android.content.Intent
import android.os.Bundle
import android.view.View
import android.widget.Button
import android.widget.ImageView
import android.widget.ProgressBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.example.robotcontroller.R
import com.example.robotcontroller.connection.ConnectionManager
import com.example.robotcontroller.state.ConnectionType
import com.example.robotcontroller.state.RobotStatusManager

class ConnectingActivity : AppCompatActivity() {

    private lateinit var tvConnectingMessage: TextView
    private lateinit var tvPleaseWait: TextView
    private lateinit var progressConnecting: ProgressBar
    private lateinit var btnRetryConnection: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_connecting)

        tvConnectingMessage = findViewById(R.id.tvConnectingMessage)
        tvPleaseWait = findViewById(R.id.tvPleaseWait)
        progressConnecting = findViewById(R.id.progressConnecting)
        btnRetryConnection = findViewById(R.id.btnRetryConnection)
        val ivMethod = findViewById<ImageView>(R.id.ivConnectingMethod)

        findViewById<Button>(R.id.btnBackConnecting).setOnClickListener {
            ConnectionManager.disconnect()
            finish()
        }

        val type = RobotStatusManager.connectionType.value
        ivMethod.setImageResource(
            if (type == ConnectionType.WIFI) android.R.drawable.ic_menu_share
            else android.R.drawable.stat_sys_data_bluetooth
        )

        btnRetryConnection.setOnClickListener { beginConnection() }
        beginConnection()
    }

    private fun beginConnection() {
        val type = RobotStatusManager.connectionType.value
        progressConnecting.visibility = View.VISIBLE
        btnRetryConnection.visibility = View.GONE
        tvPleaseWait.text = "Please wait..."

        if (type == ConnectionType.WIFI) {
            val ip = RobotStatusManager.esp32Ip.value
            val port = RobotStatusManager.esp32Port.value
            tvConnectingMessage.text = "Connecting to ESP32 via Wi-Fi ($ip:$port)..."
            ConnectionManager.connectWifi(ip, port) { success, message ->
                handleResult(success, message)
            }
        } else {
            val addr = RobotStatusManager.bluetoothAddress.value
            tvConnectingMessage.text = "Connecting to ESP32 via Bluetooth..."
            ConnectionManager.connectBluetooth(this, addr) { success, message ->
                handleResult(success, message)
            }
        }
    }

    private fun handleResult(success: Boolean, message: String) {
        progressConnecting.visibility = View.GONE
        if (success) {
            startActivity(Intent(this, ConnectionSuccessActivity::class.java))
            finish()
        } else {
            tvConnectingMessage.text = "Connection Failed"
            tvPleaseWait.text = message
            btnRetryConnection.visibility = View.VISIBLE
        }
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/ui/ConnectionSuccessActivity.kt": r'''
package com.example.robotcontroller.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.ProgressBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import com.example.robotcontroller.R
import com.example.robotcontroller.command.CommandCatalog
import com.example.robotcontroller.command.CommandSender
import com.example.robotcontroller.state.ConnectionType
import com.example.robotcontroller.state.RobotStatusManager
import kotlinx.coroutines.launch

class ConnectionSuccessActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_connection_success)

        val tvMethod = findViewById<TextView>(R.id.tvSuccessMethod)
        val tvBattery = findViewById<TextView>(R.id.tvSuccessBattery)
        val pbBattery = findViewById<ProgressBar>(R.id.pbSuccessBattery)

        tvMethod.text = if (RobotStatusManager.connectionType.value == ConnectionType.WIFI) "Wi-Fi" else "Bluetooth"

        CommandCatalog.findByCode("L1")?.let { cmd ->
            CommandSender.sendCommand(cmd) { _, _ -> }
        }

        lifecycleScope.launch {
            RobotStatusManager.batteryLevel.collect { pct ->
                if (pct == null) {
                    tvBattery.text = "--%"
                    pbBattery.progress = 0
                } else {
                    tvBattery.text = "$pct%"
                    pbBattery.progress = pct
                }
            }
        }

        findViewById<Button>(R.id.btnGoVoice).setOnClickListener {
            startActivity(Intent(this, VoiceControlActivity::class.java))
        }
        findViewById<Button>(R.id.btnGoManual).setOnClickListener {
            startActivity(Intent(this, ManualControlActivity::class.java))
        }
        findViewById<Button>(R.id.btnGoStatus).setOnClickListener {
            startActivity(Intent(this, RobotStatusActivity::class.java))
        }
        findViewById<Button>(R.id.btnGoAlerts).setOnClickListener {
            startActivity(Intent(this, NotificationsActivity::class.java))
        }
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/ui/VoiceControlActivity.kt": r'''
package com.example.robotcontroller.ui

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Bundle
import android.view.View
import android.widget.Button
import android.widget.FrameLayout
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import androidx.lifecycle.lifecycleScope
import com.example.robotcontroller.R
import com.example.robotcontroller.command.CommandCatalog
import com.example.robotcontroller.command.CommandEncoder
import com.example.robotcontroller.command.CommandSender
import com.example.robotcontroller.command.EncodeResult
import com.example.robotcontroller.state.ConnectionState
import com.example.robotcontroller.state.ConnectionType
import com.example.robotcontroller.state.RobotStatusManager
import com.example.robotcontroller.video.VideoManager
import com.example.robotcontroller.voice.VoiceRecognitionManager
import kotlinx.coroutines.launch

class VoiceControlActivity : AppCompatActivity() {

    private lateinit var voiceManager: VoiceRecognitionManager
    private lateinit var tvRecognizedText: TextView
    private lateinit var tvCommandSent: TextView
    private lateinit var tvPromptHint: TextView

    private val audioPermLauncher = registerForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { granted ->
        if (granted) voiceManager.startListening()
        else Toast.makeText(this, "Microphone permission is required", Toast.LENGTH_SHORT).show()
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_voice_control)

        tvRecognizedText = findViewById(R.id.tvRecognizedText)
        tvCommandSent = findViewById(R.id.tvVoiceCommandSent)
        tvPromptHint = findViewById(R.id.tvVoicePromptHint)

        val videoContainer = findViewById<FrameLayout>(R.id.videoContainerVoice)
        val ivVideo = findViewById<ImageView>(R.id.ivVoiceVideo)
        val tvVideoPlaceholder = findViewById<TextView>(R.id.tvVoiceVideoPlaceholder)
        val tvRecBadge = findViewById<TextView>(R.id.tvVoiceRecBadge)
        val btnHideVideo = findViewById<Button>(R.id.btnVoiceHideVideo)
        val btnRecord = findViewById<Button>(R.id.btnVoiceRecord)

        findViewById<Button>(R.id.btnVoiceBack).setOnClickListener { finish() }

        voiceManager = VoiceRecognitionManager(
            context = this,
            onReady = { tvPromptHint.text = "Listening... Speak command now" },
            onResultText = { text ->
                tvPromptHint.text = "Tap to Speak (English)"
                tvRecognizedText.text = text
                processVoiceText(text)
            },
            onErrorMessage = { err ->
                tvPromptHint.text = "Tap to Speak (English)"
                Toast.makeText(this, err, Toast.LENGTH_SHORT).show()
            }
        )

        findViewById<Button>(R.id.btnMicSpeak).setOnClickListener {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO)
                == PackageManager.PERMISSION_GRANTED
            ) {
                voiceManager.startListening()
            } else {
                audioPermLauncher.launch(Manifest.permission.RECORD_AUDIO)
            }
        }

        findViewById<Button>(R.id.btnVoiceStartVideo).setOnClickListener {
            sendCode("A1")
            RobotStatusManager.updateVideoVisible(true)
            VideoManager.startStream(RobotStatusManager.streamUrl.value)
        }

        findViewById<Button>(R.id.btnVoiceStopVideo).setOnClickListener {
            sendCode("B1")
            VideoManager.stopStream()
        }

        btnHideVideo.setOnClickListener {
            val currentlyVisible = RobotStatusManager.isVideoVisible.value
            RobotStatusManager.updateVideoVisible(!currentlyVisible)
            sendCode(if (currentlyVisible) "B1" else "A1")
        }

        btnRecord.setOnClickListener {
            if (VideoManager.isRecording.value) {
                sendCode("E1")
                val saved = VideoManager.stopRecording()
                Toast.makeText(this, "Recording saved: ${saved ?: "Done"}", Toast.LENGTH_SHORT).show()
            } else {
                sendCode("D1")
                VideoManager.startRecording(this)
            }
        }

        findViewById<Button>(R.id.btnVoicePhoto).setOnClickListener {
            sendCode("C1")
            val photoName = VideoManager.takePhoto(this)
            Toast.makeText(
                this,
                if (photoName != null) "Photo saved: $photoName" else "Photo command C1 sent",
                Toast.LENGTH_SHORT
            ).show()
        }

        findViewById<Button>(R.id.btnVoiceRecordings).setOnClickListener {
            startActivity(Intent(this, RecordingsActivity::class.java))
        }

        findViewById<Button>(R.id.btnVoiceStatus).setOnClickListener {
            startActivity(Intent(this, RobotStatusActivity::class.java))
        }

        findViewById<Button>(R.id.btnVoiceAlerts).setOnClickListener {
            startActivity(Intent(this, NotificationsActivity::class.java))
        }

        findViewById<Button>(R.id.btnVoiceEmergency).setOnClickListener {
            sendCode("X1")
        }

        observeStates(videoContainer, ivVideo, tvVideoPlaceholder, tvRecBadge, btnHideVideo, btnRecord)
    }

    private fun processVoiceText(spokenText: String) {
        when (val result = CommandEncoder.encodeFromText(spokenText)) {
            is EncodeResult.Matched -> {
                val cmd = result.command
                when (cmd.code) {
                    "A1" -> {
                        RobotStatusManager.updateVideoVisible(true)
                        VideoManager.startStream(RobotStatusManager.streamUrl.value)
                    }
                    "B1" -> RobotStatusManager.updateVideoVisible(false)
                    "C1" -> VideoManager.takePhoto(this)
                    "D1" -> VideoManager.startRecording(this)
                    "E1" -> VideoManager.stopRecording()
                }
                CommandSender.sendCommand(cmd) { ok, msg ->
                    tvCommandSent.text = if (ok) "${cmd.code} (${cmd.name}) ✓" else "${cmd.code} - Failed"
                    if (!ok) Toast.makeText(this, msg, Toast.LENGTH_SHORT).show()
                }
            }
            is EncodeResult.NotFullCommand -> {
                tvCommandSent.text = "NOT FULL COMMAND"
                Toast.makeText(this, "NOT FULL COMMAND — nothing sent", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun sendCode(code: String) {
        val cmd = CommandCatalog.findByCode(code) ?: return
        CommandSender.sendCommand(cmd) { ok, msg ->
            tvCommandSent.text = if (ok) "${cmd.code} (${cmd.name}) ✓" else "${cmd.code} - Failed"
            if (!ok) Toast.makeText(this, msg, Toast.LENGTH_SHORT).show()
        }
    }

    private fun observeStates(
        videoContainer: FrameLayout,
        ivVideo: ImageView,
        tvPlaceholder: TextView,
        tvRecBadge: TextView,
        btnHideVideo: Button,
        btnRecord: Button
    ) {
        val tvConn = findViewById<TextView>(R.id.tvVoiceConnStatus)
        val tvBat = findViewById<TextView>(R.id.tvVoiceBattery)
        val tvDist = findViewById<TextView>(R.id.tvVoiceDistance)

        lifecycleScope.launch {
            RobotStatusManager.connectionState.collect { state ->
                val type = if (RobotStatusManager.connectionType.value == ConnectionType.WIFI) "Wi-Fi" else "BT"
                tvConn.text = if (state == ConnectionState.CONNECTED) "Conn: $type ✓" else "Disconnected"
            }
        }
        lifecycleScope.launch {
            RobotStatusManager.batteryLevel.collect { pct ->
                tvBat.text = "Bat: ${pct?.let { "$it%" } ?: "--%"}"
            }
        }
        lifecycleScope.launch {
            RobotStatusManager.ultrasonicDistance.collect { dist ->
                tvDist.text = "Dist: $dist"
            }
        }
        lifecycleScope.launch {
            RobotStatusManager.isVideoVisible.collect { visible ->
                videoContainer.visibility = if (visible) View.VISIBLE else View.GONE
                btnHideVideo.text = if (visible) "Hide" else "Show"
            }
        }
        lifecycleScope.launch {
            VideoManager.currentFrame.collect { bmp ->
                if (bmp != null) {
                    ivVideo.setImageBitmap(bmp)
                    tvPlaceholder.visibility = View.GONE
                }
            }
        }
        lifecycleScope.launch {
            VideoManager.isRecording.collect { rec ->
                tvRecBadge.visibility = if (rec) View.VISIBLE else View.GONE
                btnRecord.text = if (rec) "StopRec" else "Rec"
            }
        }
        lifecycleScope.launch {
            RobotStatusManager.openRecordingsEvent.collect {
                startActivity(Intent(this@VoiceControlActivity, RecordingsActivity::class.java))
            }
        }
    }

    override fun onDestroy() {
        voiceManager.destroy()
        super.onDestroy()
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/ui/ManualControlActivity.kt": r'''
package com.example.robotcontroller.ui

import android.content.Intent
import android.os.Bundle
import android.view.View
import android.widget.Button
import android.widget.EditText
import android.widget.FrameLayout
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import com.example.robotcontroller.R
import com.example.robotcontroller.command.CommandCatalog
import com.example.robotcontroller.command.CommandEncoder
import com.example.robotcontroller.command.CommandSender
import com.example.robotcontroller.command.EncodeResult
import com.example.robotcontroller.state.RobotStatusManager
import com.example.robotcontroller.video.VideoManager
import kotlinx.coroutines.launch

class ManualControlActivity : AppCompatActivity() {

    private lateinit var panelWrite: LinearLayout
    private lateinit var panelRemote: LinearLayout
    private lateinit var etWriteCommand: EditText
    private lateinit var tvWriteCommandCode: TextView
    private lateinit var tvWriteSendStatus: TextView
    private lateinit var tvRemoteMovementStatus: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_manual_control)

        panelWrite = findViewById(R.id.panelWriteControl)
        panelRemote = findViewById(R.id.panelRemoteControl)
        etWriteCommand = findViewById(R.id.etWriteCommand)
        tvWriteCommandCode = findViewById(R.id.tvWriteCommandCode)
        tvWriteSendStatus = findViewById(R.id.tvWriteSendStatus)
        tvRemoteMovementStatus = findViewById(R.id.tvRemoteMovementStatus)

        findViewById<Button>(R.id.btnManualBack).setOnClickListener { finish() }
        findViewById<Button>(R.id.btnManualStatus).setOnClickListener {
            startActivity(Intent(this, RobotStatusActivity::class.java))
        }

        findViewById<Button>(R.id.btnTabWrite).setOnClickListener {
            panelWrite.visibility = View.VISIBLE
            panelRemote.visibility = View.GONE
        }

        findViewById<Button>(R.id.btnTabRemote).setOnClickListener {
            panelWrite.visibility = View.GONE
            panelRemote.visibility = View.VISIBLE
        }

        setupWriteControl()
        setupRemoteControl()
        observeVideo()
    }

    private fun setupWriteControl() {
        findViewById<Button>(R.id.btnSendWriteCommand).setOnClickListener {
            val text = etWriteCommand.text.toString()
            when (val res = CommandEncoder.encodeFromText(text)) {
                is EncodeResult.Matched -> {
                    val cmd = res.command
                    tvWriteCommandCode.text = cmd.code
                    CommandSender.sendCommand(cmd) { ok, msg ->
                        tvWriteSendStatus.text = if (ok) "Status: ✓ Command ${cmd.code} (${cmd.name}) sent!" else "Status: $msg"
                    }
                }
                is EncodeResult.NotFullCommand -> {
                    tvWriteCommandCode.text = "NOT FULL COMMAND"
                    tvWriteSendStatus.text = "Status: Incomplete command — nothing sent"
                }
            }
        }

        val container = findViewById<LinearLayout>(R.id.llCommandReferenceList)
        for (cmd in CommandCatalog.allCommands) {
            val tv = TextView(this).apply {
                text = "[${cmd.code}] ${cmd.name} — \"${cmd.samplePhrases.firstOrNull().orEmpty()}\""
                textSize = 13f
                setPadding(18, 14, 18, 14)
                setTextColor(getColor(R.color.text_dark))
                setBackgroundResource(R.drawable.bg_card_rounded)
                setOnClickListener {
                    etWriteCommand.setText(cmd.samplePhrases.firstOrNull().orEmpty())
                }
            }
            val lp = LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
            ).apply { bottomMargin = 8 }
            container.addView(tv, lp)
        }
    }

    private fun setupRemoteControl() {
        bindRemoteBtn(R.id.btnRemoteForward, "F", "Forward")
        bindRemoteBtn(R.id.btnRemoteBackward, "B", "Backward")
        bindRemoteBtn(R.id.btnRemoteLeft, "L", "Turning Left")
        bindRemoteBtn(R.id.btnRemoteRight, "R", "Turning Right")
        bindRemoteBtn(R.id.btnRemoteStop, "S", "Stopped")

        bindRemoteBtn(R.id.btnNeckLeft, "T", "Neck Left")
        bindRemoteBtn(R.id.btnNeckCenter, "V", "Neck Center")
        bindRemoteBtn(R.id.btnNeckRight, "U", "Neck Right")
        bindRemoteBtn(R.id.btnNeckUp, "W", "Neck Up")
        bindRemoteBtn(R.id.btnNeckDown, "X", "Neck Down")
        bindRemoteBtn(R.id.btnNeckStop, "Z", "Neck Stopped")

        findViewById<Button>(R.id.btnRemoteShowVideo).setOnClickListener {
            sendRemoteCode("A1", "Live Video ON")
            RobotStatusManager.updateVideoVisible(true)
            VideoManager.startStream(RobotStatusManager.streamUrl.value)
        }
        findViewById<Button>(R.id.btnRemoteHideVideo).setOnClickListener {
            val visible = RobotStatusManager.isVideoVisible.value
            RobotStatusManager.updateVideoVisible(!visible)
            sendRemoteCode(if (visible) "B1" else "A1", if (visible) "Video Hidden" else "Video Shown")
        }
        findViewById<Button>(R.id.btnRemotePhoto).setOnClickListener {
            sendRemoteCode("C1", "Photo Capture")
            val name = VideoManager.takePhoto(this)
            if (name != null) Toast.makeText(this, "Saved $name", Toast.LENGTH_SHORT).show()
        }

        bindRemoteBtn(R.id.btnRemoteAvoidOn, "F1", "Obstacle Avoidance ON")
        bindRemoteBtn(R.id.btnRemoteAvoidOff, "G1", "Obstacle Avoidance OFF")
        bindRemoteBtn(R.id.btnRemoteDistance, "I1", "Checking Ultrasonic Distance")
        bindRemoteBtn(R.id.btnRemoteLightsOn, "P1", "Lights ON")
        bindRemoteBtn(R.id.btnRemoteLightsOff, "Q1", "Lights OFF")
        bindRemoteBtn(R.id.btnRemoteSpeedUp, "N1", "Speed Increased")
        bindRemoteBtn(R.id.btnRemoteSpeedDown, "O1", "Speed Decreased")
        bindRemoteBtn(R.id.btnRemoteEmergency, "X1", "EMERGENCY STOP!")

        findViewById<Button>(R.id.btnRemoteAlerts).setOnClickListener {
            startActivity(Intent(this, NotificationsActivity::class.java))
        }
        findViewById<Button>(R.id.btnRemoteRecordings).setOnClickListener {
            startActivity(Intent(this, RecordingsActivity::class.java))
        }
    }

    private fun bindRemoteBtn(viewId: Int, code: String, label: String) {
        findViewById<Button>(viewId).setOnClickListener {
            sendRemoteCode(code, label)
        }
    }

    private fun sendRemoteCode(code: String, label: String) {
        val cmd = CommandCatalog.findByCode(code) ?: return
        CommandSender.sendCommand(cmd) { ok, msg ->
            tvRemoteMovementStatus.text = if (ok) "Robot Movement: $label ($code)" else "Error: $msg"
        }
    }

    private fun observeVideo() {
        val container = findViewById<FrameLayout>(R.id.videoContainerRemote)
        val ivVideo = findViewById<ImageView>(R.id.ivRemoteVideo)
        val placeholder = findViewById<TextView>(R.id.tvRemoteVideoPlaceholder)
        val btnHide = findViewById<Button>(R.id.btnRemoteHideVideo)

        lifecycleScope.launch {
            RobotStatusManager.isVideoVisible.collect { visible ->
                container.visibility = if (visible) View.VISIBLE else View.GONE
                btnHide.text = if (visible) "Hide Vid" else "Show Vid"
            }
        }
        lifecycleScope.launch {
            VideoManager.currentFrame.collect { bmp ->
                if (bmp != null) {
                    ivVideo.setImageBitmap(bmp)
                    placeholder.visibility = View.GONE
                }
            }
        }
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/ui/RobotStatusActivity.kt": r'''
package com.example.robotcontroller.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.ProgressBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import com.example.robotcontroller.R
import com.example.robotcontroller.command.CommandCatalog
import com.example.robotcontroller.command.CommandSender
import com.example.robotcontroller.state.ConnectionType
import com.example.robotcontroller.state.RobotStatusManager
import kotlinx.coroutines.launch

class RobotStatusActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_robot_status)

        val tvStatus = findViewById<TextView>(R.id.tvInfoRobotStatus)
        val tvBat = findViewById<TextView>(R.id.tvInfoBattery)
        val pbBat = findViewById<ProgressBar>(R.id.pbInfoBattery)
        val tvDist = findViewById<TextView>(R.id.tvInfoDistance)
        val tvConn = findViewById<TextView>(R.id.tvInfoConnection)
        val tvLastCmd = findViewById<TextView>(R.id.tvInfoLastCommand)
        val tvVideoStatus = findViewById<TextView>(R.id.tvInfoVideoStatus)
        val btnToggleVideo = findViewById<Button>(R.id.btnInfoToggleVideo)

        findViewById<Button>(R.id.btnStatusBack).setOnClickListener { finish() }

        btnToggleVideo.setOnClickListener {
            val visible = RobotStatusManager.isVideoVisible.value
            RobotStatusManager.updateVideoVisible(!visible)
            val code = if (visible) "B1" else "A1"
            CommandCatalog.findByCode(code)?.let { CommandSender.sendCommand(it) { _, _ -> } }
        }

        findViewById<Button>(R.id.btnInfoOpenRecordings).setOnClickListener {
            startActivity(Intent(this, RecordingsActivity::class.java))
        }

        findViewById<Button>(R.id.btnInfoRefreshTelemetry).setOnClickListener {
            CommandCatalog.findByCode("L1")?.let { CommandSender.sendCommand(it) { _, _ -> } }
            CommandCatalog.findByCode("I1")?.let { CommandSender.sendCommand(it) { _, _ -> } }
        }

        lifecycleScope.launch {
            RobotStatusManager.robotStatus.collect { tvStatus.text = it }
        }
        lifecycleScope.launch {
            RobotStatusManager.batteryLevel.collect { pct ->
                tvBat.text = pct?.let { "$it%" } ?: "--%"
                pbBat.progress = pct ?: 0
            }
        }
        lifecycleScope.launch {
            RobotStatusManager.ultrasonicDistance.collect { tvDist.text = it }
        }
        lifecycleScope.launch {
            RobotStatusManager.connectionType.collect { type ->
                tvConn.text = when (type) {
                    ConnectionType.WIFI -> "Wi-Fi (${RobotStatusManager.esp32Ip.value})"
                    ConnectionType.BLUETOOTH -> "Bluetooth (${RobotStatusManager.bluetoothAddress.value})"
                    ConnectionType.NONE -> "Not Connected"
                }
            }
        }
        lifecycleScope.launch {
            RobotStatusManager.lastCommand.collect { tvLastCmd.text = it }
        }
        lifecycleScope.launch {
            RobotStatusManager.videoStatus.collect { tvVideoStatus.text = it }
        }
        lifecycleScope.launch {
            RobotStatusManager.isVideoVisible.collect { visible ->
                btnToggleVideo.text = if (visible) "Hide Video" else "Show Video"
            }
        }
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/ui/NotificationsActivity.kt": r'''
package com.example.robotcontroller.ui

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import com.example.robotcontroller.R
import com.example.robotcontroller.command.IncomingCommandProtocol
import com.example.robotcontroller.model.NotificationItem
import com.example.robotcontroller.state.RobotStatusManager
import kotlinx.coroutines.launch

class NotificationsActivity : AppCompatActivity() {

    private var showingProtocolList = false
    private lateinit var adapter: NotificationAdapter

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_notifications)

        findViewById<Button>(R.id.btnNotifBack).setOnClickListener { finish() }

        val rv = findViewById<RecyclerView>(R.id.rvNotifications)
        rv.layoutManager = LinearLayoutManager(this)
        adapter = NotificationAdapter()
        rv.adapter = adapter

        findViewById<Button>(R.id.btnShowLiveLog).setOnClickListener {
            showingProtocolList = false
            updateList(RobotStatusManager.notifications.value)
        }

        findViewById<Button>(R.id.btnShowAll20).setOnClickListener {
            showingProtocolList = true
            val protocolItems = IncomingCommandProtocol.allIncoming.map {
                NotificationItem(it.code, it.title, it.description, it.category.name, it.isAlert)
            }
            adapter.submit(protocolItems)
        }

        lifecycleScope.launch {
            RobotStatusManager.notifications.collect { list ->
                if (!showingProtocolList) {
                    updateList(list)
                }
            }
        }
    }

    private fun updateList(liveList: List<NotificationItem>) {
        if (liveList.isEmpty()) {
            val protocolItems = IncomingCommandProtocol.allIncoming.map {
                NotificationItem(it.code, it.title, it.description, "Waiting", it.isAlert)
            }
            adapter.submit(protocolItems)
        } else {
            adapter.submit(liveList)
        }
    }

    private class NotificationAdapter : RecyclerView.Adapter<NotificationAdapter.VH>() {
        private var items: List<NotificationItem> = emptyList()

        fun submit(newItems: List<NotificationItem>) {
            items = newItems
            notifyDataSetChanged()
        }

        class VH(view: View) : RecyclerView.ViewHolder(view) {
            val tvCode: TextView = view.findViewById(R.id.tvNotifCode)
            val tvTitle: TextView = view.findViewById(R.id.tvNotifTitle)
            val tvDetail: TextView = view.findViewById(R.id.tvNotifDetail)
            val tvTime: TextView = view.findViewById(R.id.tvNotifTime)
        }

        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): VH {
            val v = LayoutInflater.from(parent.context).inflate(R.layout.item_notification, parent, false)
            return VH(v)
        }

        override fun onBindViewHolder(holder: VH, position: Int) {
            val item = items[position]
            holder.tvCode.text = item.code
            holder.tvTitle.text = item.title
            holder.tvDetail.text = item.detail
            holder.tvTime.text = item.timestamp
            val colorRes = when {
                item.isAlert -> R.color.red_danger
                item.code.startsWith("M") -> R.color.green_primary
                else -> R.color.orange_warn
            }
            holder.tvCode.setBackgroundColor(holder.itemView.context.getColor(colorRes))
        }

        override fun getItemCount(): Int = items.size
    }
}
''',

    "app/src/main/java/com/example/robotcontroller/ui/RecordingsActivity.kt": r'''
package com.example.robotcontroller.ui

import android.graphics.BitmapFactory
import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.ImageView
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import com.example.robotcontroller.R
import com.example.robotcontroller.video.VideoManager
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch
import java.io.File

class RecordingsActivity : AppCompatActivity() {

    private lateinit var ivPreview: ImageView
    private var playbackJob: Job? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_recordings)

        ivPreview = findViewById(R.id.ivRecordingPreview)
        val tvEmpty = findViewById<TextView>(R.id.tvRecEmpty)
        val rv = findViewById<RecyclerView>(R.id.rvRecordings)

        findViewById<Button>(R.id.btnRecBack).setOnClickListener { finish() }

        val root = VideoManager.getRecordingsRoot(this)
        val files = root.listFiles()?.sortedByDescending { it.lastModified() } ?: emptyList()

        if (files.isEmpty()) {
            tvEmpty.visibility = View.VISIBLE
        } else {
            rv.layoutManager = LinearLayoutManager(this)
            rv.adapter = RecordingAdapter(files) { selected ->
                openRecordingItem(selected)
            }
        }
    }

    private fun openRecordingItem(file: File) {
        playbackJob?.cancel()
        if (file.isFile) {
            val bmp = BitmapFactory.decodeFile(file.absolutePath)
            if (bmp != null) ivPreview.setImageBitmap(bmp)
        } else if (file.isDirectory) {
            val frames = file.listFiles()?.sortedBy { it.name } ?: emptyList()
            playbackJob = lifecycleScope.launch {
                for (frame in frames) {
                    if (!isActive) break
                    val bmp = BitmapFactory.decodeFile(frame.absolutePath)
                    if (bmp != null) ivPreview.setImageBitmap(bmp)
                    delay(80)
                }
            }
        }
    }

    private class RecordingAdapter(
        private val items: List<File>,
        private val onOpen: (File) -> Unit
    ) : RecyclerView.Adapter<RecordingAdapter.VH>() {

        class VH(view: View) : RecyclerView.ViewHolder(view) {
            val tvName: TextView = view.findViewById(R.id.tvRecordingName)
            val btnOpen: Button = view.findViewById(R.id.btnPlayRecording)
        }

        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): VH {
            val v = LayoutInflater.from(parent.context).inflate(R.layout.item_recording, parent, false)
            return VH(v)
        }

        override fun onBindViewHolder(holder: VH, position: Int) {
            val f = items[position]
            holder.tvName.text = if (f.isDirectory) "🎥 ${f.name} (${f.listFiles()?.size ?: 0} frames)" else "📷 ${f.name}"
            holder.btnOpen.setOnClickListener { onOpen(f) }
        }

        override fun getItemCount(): Int = items.size
    }
}
''',

    ".github/workflows/android.yml": r"""
name: Build IROBO APK
on:
  push:
    branches: [ main, master ]
  workflow_dispatch:
permissions:
  contents: read
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Generate Android project files
        run: python create_app.py
      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: '17'
      - name: Set up Android SDK
        uses: android-actions/setup-android@v4
      - name: Install Android SDK packages
        run: |
          yes | sdkmanager --licenses >/dev/null || true
          sdkmanager "platform-tools" "platforms;android-35" "build-tools;35.0.0"
      - name: Set up Gradle
        uses: gradle/actions/setup-gradle@v4
        with:
          gradle-version: '8.9'
      - name: Build Debug APK
        run: gradle :app:assembleDebug --no-daemon
      - name: Upload APK Artifact
        uses: actions/upload-artifact@v4
        with:
          name: irobo-controller-apk
          path: app/build/outputs/apk/debug/app-debug.apk
          if-no-files-found: error
"""

}

for path, content in files.items():
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.lstrip("\n"))

print(f"Generated {len(files)} project files successfully!")