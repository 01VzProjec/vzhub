package com.vztechcore.vzhub.ui.screens.home.sheets

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vztechcore.vzhub.ui.theme.PlusJakarta

// Menu lateral - mais largo, pontas direitas arredondadas no ModalDrawerSheet
// SEM botoes por enquanto, vamos configurar ainda
@Composable
fun DrawerContent(
    modifier: Modifier = Modifier
) {
    Column(
        modifier = modifier.fillMaxHeight().width(340.dp).background(Color(0xFF0A0E1A)).padding(20.dp)
    ) {
        Text("VzHub", color = Color.White, fontFamily = PlusJakarta, fontWeight = FontWeight.Bold, fontSize = 26.sp)
        Text("Hub de IAs", color = Color(0xFF94A3B8), fontFamily = PlusJakarta, fontSize = 14.sp)
        Spacer(modifier = Modifier.weight(1f))
        Text("Vamos configurar ainda...", color = Color(0xFF64748B), fontFamily = PlusJakarta, fontSize = 12.sp)
    }
}
