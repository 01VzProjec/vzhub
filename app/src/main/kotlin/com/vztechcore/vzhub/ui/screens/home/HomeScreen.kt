package com.vztechcore.vzhub.ui.screens.home

import android.graphics.Color
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInHorizontally
import androidx.compose.animation.slideOutHorizontally
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ChevronLeft
import androidx.compose.material3.DrawerValue
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalDrawerSheet
import androidx.compose.material3.ModalNavigationDrawer
import androidx.compose.material3.Scaffold
import androidx.compose.material3.rememberDrawerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color as ComposeColor
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.lifecycle.viewmodel.compose.viewModel
import coil.compose.AsyncImage
import com.vztechcore.vzhub.ui.components.VzHubTopBar
import com.vztechcore.vzhub.ui.screens.home.sheets.DrawerContent
import com.vztechcore.vzhub.ui.theme.DarkBackground
import kotlinx.coroutines.launch

@Composable
fun HomeScreen(
    viewModel: HomeViewModel = viewModel()
) {
    val state by viewModel.uiState.collectAsState()
    val drawerState = rememberDrawerState(initialValue = DrawerValue.Closed)
    val scope = rememberCoroutineScope()
    var isTopBarCollapsed by remember { mutableStateOf(false) }

    ModalNavigationDrawer(
        drawerState = drawerState,
        // Drawer mais largo + 2 pontas do lado direito arredondadas
        drawerContent = {
            ModalDrawerSheet(
                drawerContainerColor = ComposeColor(0xFF0A0E1A),
                drawerShape = RoundedCornerShape(topEnd = 24.dp, bottomEnd = 24.dp),
                modifier = Modifier.width(340.dp)
            ) {
                DrawerContent()
            }
        },
        scrimColor = ComposeColor.Black.copy(alpha = 0.6f)
    ) {
        Scaffold(
            containerColor = ComposeColor.Black,
            contentWindowInsets = WindowInsets(0, 0, 0, 0)
        ) { padding ->
            Box(modifier = Modifier.fillMaxSize().background(ComposeColor.Black).padding(padding)) {
                Column(modifier = Modifier.fillMaxSize()) {
                    // TopBar - animacao de gaveta fechando para a direita quando minimiza
                    AnimatedVisibility(
                        visible = !isTopBarCollapsed,
                        enter = slideInHorizontally(initialOffsetX = { it }, animationSpec = tween(350)) + fadeIn(animationSpec = tween(350)),
                        exit = slideOutHorizontally(targetOffsetX = { it }, animationSpec = tween(350)) + fadeOut(animationSpec = tween(350))
                    ) {
                        Box(modifier = Modifier.statusBarsPadding()) {
                            VzHubTopBar(
                                topTabs = state.topTabs,
                                allAi = state.allAi,
                                selectedTabId = state.selectedTabId,
                                onMenuClick = { scope.launch { drawerState.open() } },
                                onTabClick = { viewModel.selectTab(it) },
                                onMoreSelect = { viewModel.selectFromSheet(it) },
                                onCollapseClick = { isTopBarCollapsed = true }
                            )
                        }
                    }

                    // WebView tela cheia menos a barra de info do celular
                    // Fundo preto na WebView
                    Box(modifier = Modifier.weight(1f).fillMaxSize().background(ComposeColor.Black)) {
                        AndroidView(
                            factory = { ctx ->
                                WebView(ctx).apply {
                                    setBackgroundColor(Color.BLACK)
                                    settings.javaScriptEnabled = true
                                    settings.domStorageEnabled = true
                                    settings.databaseEnabled = true
                                    webViewClient = WebViewClient()
                                    loadUrl(state.currentUrl)
                                }
                            },
                            update = { it.loadUrl(state.currentUrl) },
                            modifier = Modifier.fillMaxSize()
                        )
                        AsyncImage(model = "https://via.placeholder.com/1x1", contentDescription = null, modifier = Modifier.size(1.dp))
                    }
                }

                // Meia-lua < do lado direito quando a barra esta fechada
                // Encostada no lado do celular, quando aperta a barra volta com efeito gaveta
                if (isTopBarCollapsed) {
                    Box(
                        modifier = Modifier.align(Alignment.TopEnd).statusBarsPadding().padding(top = 12.dp),
                        contentAlignment = Alignment.Center
                    ) {
                        Box(
                            modifier = Modifier.width(32.dp).height(64.dp).clip(RoundedCornerShape(topStart = 32.dp, bottomStart = 32.dp)).background(ComposeColor(0xFF0A0E1A)).clickable { isTopBarCollapsed = false },
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(Icons.Default.ChevronLeft, contentDescription = "Mostrar barra", tint = ComposeColor.White, modifier = Modifier.size(22.dp))
                        }
                    }
                }
            }
        }
    }
}
