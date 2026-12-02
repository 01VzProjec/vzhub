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
