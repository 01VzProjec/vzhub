package com.vztechcore.vzhub

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import com.vztechcore.vzhub.ui.screens.home.HomeScreen
import com.vztechcore.vzhub.ui.theme.VzHubTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            VzHubTheme {
                HomeScreen()
            }
        }
    }
}
