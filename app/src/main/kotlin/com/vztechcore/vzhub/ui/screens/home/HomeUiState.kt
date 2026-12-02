package com.vztechcore.vzhub.ui.screens.home

data class AiTab(
    val id: String,
    val name: String,
    val url: String,
    val isTop: Boolean = false
)

data class HomeUiState(
    val selectedTabId: String = "meta",
    val currentUrl: String = "https://www.meta.ai",
    val showAllAiSheet: Boolean = false,
    val isDrawerOpen: Boolean = false,
    val topTabs: List<AiTab> = listOf(
        AiTab("meta", "Meta AI", "https://www.meta.ai", true),
        AiTab("gemini", "Gemini", "https://gemini.google.com", true),
        AiTab("deepseek", "DeepSeek", "https://chat.deepseek.com", true)
    ),
    val allAi: List<AiTab> = listOf(
        AiTab("meta", "Meta AI - web", "https://www.meta.ai"),
        AiTab("gemini", "Gemini - web", "https://gemini.google.com"),
        AiTab("chatgpt", "ChatGPT - web", "https://chat.openai.com"),
        AiTab("deepseek", "DeepSeek - web", "https://chat.deepseek.com"),
        AiTab("qwen", "Qwen AI - web", "https://chat.qwen.ai")
    )
)
