# edit.py - CORRECAO: mover screens/ para dentro de ui/
# Roda: python3 edit.py
# Faz: move screens/ -> ui/screens/, cria components/ e navigation/, arruma imports

import pathlib, shutil, re
ROOT = pathlib.Path(".")
BASE = ROOT / "app/src/main/kotlin/com/vztechcore/vzhub"
OLD_SCREENS = BASE / "screens"
NEW_UI = BASE / "ui"
NEW_SCREENS = NEW_UI / "screens"

def write(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print(f"OK: {path}")

# 1. Cria ui/ e move screens/ se existir
if OLD_SCREENS.exists():
    NEW_UI.mkdir(parents=True, exist_ok=True)
    if NEW_SCREENS.exists():
        shutil.rmtree(NEW_SCREENS)
    shutil.move(str(OLD_SCREENS), str(NEW_SCREENS))
    print("OK: screens/ movido para ui/screens/")

# 2. Cria components/ e navigation/
(NEW_UI / "components").mkdir(parents=True, exist_ok=True)
(NEW_UI / "navigation").mkdir(parents=True, exist_ok=True)
(NEW_UI / "theme").mkdir(parents=True, exist_ok=True)

# 3. Corrige packages em todos os .kt dentro de ui/screens/
for kt in NEW_SCREENS.rglob("*.kt"):
    text = kt.read_text(encoding="utf-8")
    # package com.vztechcore.vzhub.screens... -> com.vztechcore.vzhub.ui.screens...
    text = text.replace("package com.vztechcore.vzhub.screens", "package com.vztechcore.vzhub.ui.screens")
    text = text.replace("import com.vztechcore.vzhub.screens", "import com.vztechcore.vzhub.ui.screens")
    kt.write_text(text, encoding="utf-8")
    print(f"FIX package: {kt}")

# 4. Corrige MainActivity import
main = BASE / "MainActivity.kt"
if main.exists():
    t = main.read_text(encoding="utf-8")
    t = t.replace("import com.vztechcore.vzhub.screens.home.HomeScreen", "import com.vztechcore.vzhub.ui.screens.home.HomeScreen")
    main.write_text(t, encoding="utf-8")
    print("FIX: MainActivity import")

# 5. Cria components/TopBar.kt e BottomBar.kt - base, para nao ficar vazio
write("app/src/main/kotlin/com/vztechcore/vzhub/ui/components/TopBar.kt", """\
    package com.vztechcore.vzhub.ui.components

    import androidx.compose.material3.*
    import androidx.compose.runtime.Composable
    import androidx.compose.ui.graphics.Color

    // components/TopBar - base, TopAppBar fica em HomeScreen por enquanto
    // Depois a gente separa o TopBar completo para ca, para nao duplicar
    @Composable
    fun VzTopBarPlaceholder() {
        // placeholder, nao usar ainda
    }
""")

write("app/src/main/kotlin/com/vztechcore/vzhub/ui/components/BottomBar.kt", """\
    package com.vztechcore.vzhub.ui.components

    import androidx.compose.runtime.Composable

    // components/BottomBar - base
    // Depois a gente move a barra Verificar / Aplicar / Git para ca
    @Composable
    fun VzBottomBarPlaceholder() {
        // placeholder, nao usar ainda
    }
""")

# 6. Cria navigation/NavGraph.kt - base
write("app/src/main/kotlin/com/vztechcore/vzhub/ui/navigation/NavGraph.kt", """\
    package com.vztechcore.vzhub.ui.navigation

    // navigation/NavGraph - base, para depois
    // Por enquanto so HomeScreen, depois adiciona Git, Verificacao, etc.
    object NavGraph {
        const val HOME = "home"
        const val GIT = "git"
        const val VERIFY = "verify"
    }
""")

# 7. Garante que theme esta dentro de ui/theme/
# Se theme estava fora, move tambem - ja esta certo no edit anterior, so confere
theme_old = BASE / "ui/theme/Color.kt"
if not theme_old.exists():
    print("AVISO: ui/theme/Color.kt nao achado, verifica se o edit anterior criou")

print("FIM - Estrutura corrigida: tudo dentro de ui/")
print("Estrutura final:")
print("  ui/theme/")
print("  ui/screens/home/")
print("  ui/components/")
print("  ui/navigation/")