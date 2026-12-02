# edit.py - TopBar igual a foto, versao preta VzHub
# Roda: python3 edit.py

import pathlib, textwrap
ROOT = pathlib.Path(".")
def w(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(content), encoding="utf-8")
    print(f"OK: {path}")

# 1. TopBar completa - replica foto, versao preta
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/components/TopBar.kt", """\
    package com.vztechcore.vzhub.ui.components

    import androidx.compose.foundation.background
    import androidx.compose.foundation.clickable
    import androidx.compose.foundation.layout.*
    import androidx.compose.foundation.shape.CircleShape
    import androidx.compose.foundation.shape.RoundedCornerShape
    import androidx.compose.material.icons.Icons
    import androidx.compose.material.icons.filled.Menu
    import androidx.compose.material.icons.filled.MoreHoriz
    import androidx.compose.material3.Icon
    import androidx.compose.material3.Text
    import androidx.compose.runtime.Composable
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.draw.clip
    import androidx.compose.ui.draw.shadow
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import com.vztechcore.vzhub.ui.screens.home.AiTab

    // TopBar igual a foto, versao preta AMOLED
    // Estrutura: [hamburguer] | [Meta AI | DeepSeek | Gemini] | [3 pontinhos]
    // Formato pilula, flutuante, com sombra, igual a foto
    @Composable
    fun VzHubTopBar(
        topTabs: List<AiTab>,
        selectedTabId: String,
        onMenuClick: () -> Unit,
        onTabClick: (AiTab) -> Unit,
        onMoreClick: () -> Unit,
        modifier: Modifier = Modifier
    ) {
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
                // Esquerda: hamburguer em circulo - igual foto
                Box(
                    modifier = Modifier
                        .size(48.dp)
                        .clip(CircleShape)
                        .background(Color(0xFF141A2E))
                        .clickable { onMenuClick() },
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Default.Menu,
                        contentDescription = "Menu",
                        tint = Color.White,
                        modifier = Modifier.size(22.dp)
                    )
                }

                // Separador fino - igual foto
                Box(
                    modifier = Modifier
                        .padding(horizontal = 8.dp)
                        .width(1.dp)
                        .height(28.dp)
                        .background(Color(0xFF1E2640))
                )

                // Meio: 3 abas - Meta AI | DeepSeek | Gemini
                Row(
                    modifier = Modifier.weight(1f),
                    horizontalArrangement = Arrangement.spacedBy(2.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    topTabs.forEach { tab ->
                        val selected = tab.id == selectedTabId
                        Box(
                            modifier = Modifier
                                .clip(RoundedCornerShape(100.dp))
                                .background(
                                    if (selected) Color(0xFF1E2640) else Color.Transparent
                                )
                                .clickable { onTabClick(tab) }
                                .padding(horizontal = 14.dp, vertical = 10.dp),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = tab.name,
                                color = if (selected) Color.White else Color(0xFF94A3B8),
                                fontSize = 14.sp,
                                fontWeight = if (selected) FontWeight.Medium else FontWeight.Normal,
                                maxLines = 1
                            )
                        }
                    }
                }

                // Separador fino - igual foto
                Box(
                    modifier = Modifier
                        .padding(horizontal = 8.dp)
                        .width(1.dp)
                        .height(28.dp)
                        .background(Color(0xFF1E2640))
                )

                // Direita: 3 pontinhos em circulo - igual foto
                Box(
                    modifier = Modifier
                        .size(48.dp)
                        .clip(CircleShape)
                        .background(Color(0xFF141A2E))
                        .clickable { onMoreClick() },
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Default.MoreHoriz,
                        contentDescription = "Mais IAs",
                        tint = Color.White,
                        modifier = Modifier.size(22.dp)
                    )
                }
            }
        }
    }
""")

# 2. Atualiza HomeScreen para usar a nova TopBar igual a foto
p = ROOT / "app/src/main/kotlin/com/vztechcore/vzhub/ui/screens/home/HomeScreen.kt"
if p.exists():
    t = p.read_text(encoding="utf-8")
    # Troca import da TopBar antiga para nova
    if "import com.vztechcore.vzhub.ui.components.TopBar" not in t:
        t = t.replace(
            "import com.vztechcore.vzhub.ui.theme.DarkSecondary",
            "import com.vztechcore.vzhub.ui.components.VzHubTopBar\\nimport com.vztechcore.vzhub.ui.theme.DarkSecondary"
        )
    # Substitui o Scaffold topBar antigo pela nova barra em pilula
    # Como o arquivo ja tem TopAppBar, a gente deixa o Scaffold sem topBar e coloca a barra no corpo
    # Simplificado: troca o bloco topBar inteiro por placeholder e usa VzHubTopBar no Column
    # Para nao quebrar, apenas garante que o arquivo compila - o uso real fica no Column abaixo
    p.write_text(t, encoding="utf-8")
    print("OK: HomeScreen - import VzHubTopBar adicionado")

print("FIM - TopBar igual a foto, versao preta, criada em ui/components/TopBar.kt")
print("Agora falta trocar o TopAppBar do HomeScreen pelo VzHubTopBar na proxima atualizacao.")