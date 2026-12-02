# edit.py - VzHub: tira barra inferior, drawer bonito, submenu 3 pontinhos, fonte Plus Jakarta
# Roda: python3 edit.py

import pathlib, textwrap
ROOT = pathlib.Path(".")
def w(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(content), encoding="utf-8")
    print(f"OK: {path}")

# 1. Type.kt - Fonte Plus Jakarta
# Coloca teus arquivos em: app/src/main/res/font/plus_jakarta_sans_regular.ttf
#                          app/src/main/res/font/plus_jakarta_sans_medium.ttf
#                          app/src/main/res/font/plus_jakarta_sans_bold.ttf
# Se o nome for diferente, so troca aqui embaixo
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/theme/Type.kt", """\
    package com.vztechcore.vzhub.ui.theme

    import androidx.compose.material3.Typography
    import androidx.compose.ui.text.TextStyle
    import androidx.compose.ui.text.font.Font
    import androidx.compose.ui.text.font.FontFamily
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.unit.sp
    import com.vztechcore.vzhub.R

    // Fonte Plus Jakarta - VzHub
    // Arquivos em res/font/: plus_jakarta_sans_regular, _medium, _bold
    val PlusJakarta = FontFamily(
        Font(R.font.plus_jakarta_sans_regular, FontWeight.Normal),
        Font(R.font.plus_jakarta_sans_medium, FontWeight.Medium),
        Font(R.font.plus_jakarta_sans_bold, FontWeight.Bold)
    )

    val VzTypography = Typography(
        displayLarge = TextStyle(fontFamily = PlusJakarta, fontWeight = FontWeight.Bold, fontSize = 32.sp),
        titleLarge = TextStyle(fontFamily = PlusJakarta, fontWeight = FontWeight.Bold, fontSize = 22.sp),
        titleMedium = TextStyle(fontFamily = PlusJakarta, fontWeight = FontWeight.Medium, fontSize = 18.sp),
        bodyLarge = TextStyle(fontFamily = PlusJakarta, fontWeight = FontWeight.Normal, fontSize = 16.sp),
        bodyMedium = TextStyle(fontFamily = PlusJakarta, fontWeight = FontWeight.Normal, fontSize = 14.sp),
        labelLarge = TextStyle(fontFamily = PlusJakarta, fontWeight = FontWeight.Medium, fontSize = 14.sp),
        labelMedium = TextStyle(fontFamily = PlusJakarta, fontWeight = FontWeight.Medium, fontSize = 12.sp)
    )
""")

# 2. TopBar - com submenu flutuante dos 3 pontinhos, fonte Plus Jakarta, versao preta
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/components/TopBar.kt", """\
    package com.vztechcore.vzhub.ui.components

    import androidx.compose.foundation.background
    import androidx.compose.foundation.clickable
    import androidx.compose.foundation.layout.Box
    import androidx.compose.foundation.layout.Row
    import androidx.compose.foundation.layout.fillMaxWidth
    import androidx.compose.foundation.layout.height
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.layout.size
    import androidx.compose.foundation.layout.width
    import androidx.compose.foundation.shape.CircleShape
    import androidx.compose.foundation.shape.RoundedCornerShape
    import androidx.compose.material.icons.Icons
    import androidx.compose.material.icons.filled.Menu
    import androidx.compose.material.icons.filled.MoreHoriz
    import androidx.compose.material3.DropdownMenu
    import androidx.compose.material3.DropdownMenuItem
    import androidx.compose.material3.Icon
    import androidx.compose.material3.Text
    import androidx.compose.runtime.Composable
    import androidx.compose.runtime.getValue
    import androidx.compose.runtime.mutableStateOf
    import androidx.compose.runtime.remember
    import androidx.compose.runtime.setValue
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.draw.clip
    import androidx.compose.ui.draw.shadow
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import com.vztechcore.vzhub.ui.screens.home.AiTab
    import com.vztechcore.vzhub.ui.theme.PlusJakarta

    @Composable
    fun VzHubTopBar(
        topTabs: List<AiTab>,
        allAi: List<AiTab>,
        selectedTabId: String,
        onMenuClick: () -> Unit,
        onTabClick: (AiTab) -> Unit,
        onMoreSelect: (AiTab) -> Unit,
        modifier: Modifier = Modifier
    ) {
        var showMoreMenu by remember { mutableStateOf(false) }

        Box(
            modifier = modifier
                .fillMaxWidth()
                .background(Color(0xFF000000))
                .padding(horizontal = 16.dp, vertical = 12.dp),
            contentAlignment = Alignment.TopCenter
        ) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .shadow(8.dp, RoundedCornerShape(100.dp))
                    .clip(RoundedCornerShape(100.dp))
                    .background(Color(0xFF0A0E1A))
                    .padding(horizontal = 8.dp, vertical = 8.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                // Hamburguer em circulo
                Box(
                    modifier = Modifier.size(48.dp).clip(CircleShape).background(Color(0xFF141A2E)).clickable { onMenuClick() },
                    contentAlignment = Alignment.Center
                ) {
                    Icon(Icons.Default.Menu, contentDescription = "Menu", tint = Color.White, modifier = Modifier.size(22.dp))
                }

                Box(modifier = Modifier.padding(horizontal = 8.dp).width(1.dp).height(28.dp).background(Color(0xFF1E2640)))

                // Abas - Meta AI | DeepSeek | Gemini
                Row(modifier = Modifier.weight(1f), verticalAlignment = Alignment.CenterVertically) {
                    topTabs.forEach { tab ->
                        val selected = tab.id == selectedTabId
                        Box(
                            modifier = Modifier.clip(RoundedCornerShape(100.dp)).background(if (selected) Color(0xFF1E2640) else Color.Transparent).clickable { onTabClick(tab) }.padding(horizontal = 14.dp, vertical = 10.dp),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = tab.name,
                                color = if (selected) Color.White else Color(0xFF94A3B8),
                                fontSize = 14.sp,
                                fontFamily = PlusJakarta,
                                fontWeight = if (selected) FontWeight.Medium else FontWeight.Normal,
                                maxLines = 1
                            )
                        }
                    }
                }

                Box(modifier = Modifier.padding(horizontal = 8.dp).width(1.dp).height(28.dp).background(Color(0xFF1E2640)))

                // 3 pontinhos - abre submenu flutuante abaixo do icone
                Box {
                    Box(
                        modifier = Modifier.size(48.dp).clip(CircleShape).background(Color(0xFF141A2E)).clickable { showMoreMenu = true },
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(Icons.Default.MoreHoriz, contentDescription = "Mais IAs", tint = Color.White, modifier = Modifier.size(22.dp))
                    }

                    // Submenu flutuante - um embaixo do outro, pequeno, fecha se clicar fora
                    DropdownMenu(
                        expanded = showMoreMenu,
                        onDismissRequest = { showMoreMenu = false },
                        modifier = Modifier.background(Color(0xFF0A0E1A))
                    ) {
                        allAi.forEach { tab ->
                            DropdownMenuItem(
                                text = {
                                    Text(tab.name, color = Color.White, fontFamily = PlusJakarta, fontSize = 14.sp)
                                },
                                onClick = {
                                    showMoreMenu = false
                                    onMoreSelect(tab)
                                }
                            )
                        }
                    }
                }
            }
        }
    }
""")

# 3. DrawerSheet - Menu lateral bonito, com animacao, fecha clicando fora
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/screens/home/sheets/DrawerSheet.kt", """\
    package com.vztechcore.vzhub.ui.screens.home.sheets

    import androidx.compose.foundation.background
    import androidx.compose.foundation.clickable
    import androidx.compose.foundation.layout.Column
    import androidx.compose.foundation.layout.Row
    import androidx.compose.foundation.layout.Spacer
    import androidx.compose.foundation.layout.fillMaxHeight
    import androidx.compose.foundation.layout.fillMaxWidth
    import androidx.compose.foundation.layout.height
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.layout.width
    import androidx.compose.foundation.shape.RoundedCornerShape
    import androidx.compose.material3.Text
    import androidx.compose.runtime.Composable
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.draw.clip
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import com.vztechcore.vzhub.ui.theme.PlusJakarta

    // Conteudo do menu lateral - usado dentro do ModalNavigationDrawer
    // O Drawer ja faz animacao suave da esquerda para direita e fecha clicando fora
    @Composable
    fun DrawerContent(
        onDismiss: () -> Unit,
        modifier: Modifier = Modifier
    ) {
        Column(
            modifier = modifier
                .fillMaxHeight()
                .width(300.dp)
                .background(Color(0xFF0A0E1A))
                .padding(20.dp)
        ) {
            Text("VzHub", color = Color.White, fontFamily = PlusJakarta, fontWeight = FontWeight.Bold, fontSize = 26.sp)
            Text("Hub de IAs", color = Color(0xFF94A3B8), fontFamily = PlusJakarta, fontSize = 14.sp)
            Spacer(modifier = Modifier.height(24.dp))

            val items = listOf(
                "Inicio" to "🏠",
                "Verificacao" to "✓",
                "Git - Commits locais" to "⎇",
                "Dublagem (futuro)" to "🎙",
                "Google AI Studio (futuro)" to "📊",
                "Configuracoes" to "⚙"
            )
            items.forEach { (name, icon) ->
                Row(
                    modifier = Modifier.fillMaxWidth().clip(RoundedCornerShape(12.dp)).background(Color(0xFF141A2E)).clickable { onDismiss() }.padding(14.dp)
                ) {
                    Text(icon, color = Color.White, fontSize = 16.sp)
                    Spacer(modifier = Modifier.width(12.dp))
                    Text(name, color = Color.White, fontFamily = PlusJakarta, fontSize = 15.sp)
                }
                Spacer(modifier = Modifier.height(8.dp))
            }

            Spacer(modifier = Modifier.weight(1f))
            Text("VzTechCore", color = Color(0xFF38BDF8), fontFamily = PlusJakarta, fontSize = 12.sp)
        }
    }
""")

# 4. HomeScreen - sem barra inferior, com ModalNavigationDrawer bonito
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/screens/home/HomeScreen.kt", """\
    package com.vztechcore.vzhub.ui.screens.home

    import android.webkit.WebView
    import android.webkit.WebViewClient
    import androidx.compose.foundation.background
    import androidx.compose.foundation.layout.Box
    import androidx.compose.foundation.layout.Column
    import androidx.compose.foundation.layout.fillMaxSize
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.layout.size
    import androidx.compose.material3.DrawerValue
    import androidx.compose.material3.ModalNavigationDrawer
    import androidx.compose.material3.Scaffold
    import androidx.compose.material3.rememberDrawerState
    import androidx.compose.runtime.Composable
    import androidx.compose.runtime.collectAsState
    import androidx.compose.runtime.getValue
    import androidx.compose.runtime.rememberCoroutineScope
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.graphics.Color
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

        // Drawer bonito: animacao suave esquerda -> direita, fecha clicando fora (scrim)
        ModalNavigationDrawer(
            drawerState = drawerState,
            drawerContent = {
                DrawerContent(onDismiss = { scope.launch { drawerState.close() } })
            },
            scrimColor = Color(0xFF000000).copy(alpha = 0.6f)
        ) {
            Scaffold(
                containerColor = DarkBackground
                // SEM bottomBar - tu pediu para tirar a barra inferior
            ) { padding ->
                Column(
                    modifier = Modifier.fillMaxSize().background(DarkBackground).padding(padding)
                ) {
                    VzHubTopBar(
                        topTabs = state.topTabs,
                        allAi = state.allAi,
                        selectedTabId = state.selectedTabId,
                        onMenuClick = { scope.launch { drawerState.open() } },
                        onTabClick = { viewModel.selectTab(it) },
                        onMoreSelect = { viewModel.selectFromSheet(it) }
                    )

                    Box(modifier = Modifier.fillMaxSize().background(DarkBackground)) {
                        AndroidView(
                            factory = { ctx ->
                                WebView(ctx).apply {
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
                        AsyncImage(
                            model = "https://via.placeholder.com/1x1",
                            contentDescription = null,
                            modifier = Modifier.size(1.dp)
                        )
                    }
                }
            }
        }
    }
""")

# 5. Theme.kt - usa Plus Jakarta
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/theme/Theme.kt", """\
    package com.vztechcore.vzhub.ui.theme

    import androidx.compose.material3.MaterialTheme
    import androidx.compose.material3.darkColorScheme
    import androidx.compose.runtime.Composable

    private val DarkScheme = darkColorScheme(
        background = DarkBackground,
        surface = DarkSurface,
        surfaceVariant = DarkSurfaceVariant,
        primary = DarkPrimary,
        secondary = DarkSecondary,
        onBackground = DarkOnBackground,
        onSurface = DarkOnSurface,
        onSurfaceVariant = DarkOnSurfaceVariant,
        error = DarkError
    )

    @Composable
    fun VzHubTheme(content: @Composable () -> Unit) {
        MaterialTheme(
            colorScheme = DarkScheme,
            typography = VzTypography,
            content = content
        )
    }
""")

print("FIM - Barra inferior removida, Drawer bonito, submenu 3 pontinhos, fonte Plus Jakarta.")
print("Lembra: coloca os .ttf em app/src/main/res/font/ com nome plus_jakarta_sans_regular, _medium, _bold")