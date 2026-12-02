package com.vztechcore.vzhub.ui.screens.home

import androidx.lifecycle.ViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update

class HomeViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(HomeUiState())
    val uiState: StateFlow<HomeUiState> = _uiState.asStateFlow()

    fun selectTab(tab: AiTab) {
        _uiState.update { it.copy(selectedTabId = tab.id, currentUrl = tab.url) }
    }

    fun openAllAiSheet() { _uiState.update { it.copy(showAllAiSheet = true) } }
    fun closeAllAiSheet() { _uiState.update { it.copy(showAllAiSheet = false) } }
    fun openDrawer() { _uiState.update { it.copy(isDrawerOpen = true) } }
    fun closeDrawer() { _uiState.update { it.copy(isDrawerOpen = false) } }
    fun selectFromSheet(tab: AiTab) {
        _uiState.update { it.copy(selectedTabId = tab.id, currentUrl = tab.url, showAllAiSheet = false) }
    }
}
