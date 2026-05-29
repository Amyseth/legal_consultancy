$text = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)

# Revert Light Theme Classes Back to Dark Theme Classes
$text = $text.Replace("text-zinc-900", "text-white")
$text = $text.Replace("text-zinc-700", "text-gray-300")
$text = $text.Replace("text-zinc-600", "text-gray-400")
$text = $text.Replace("text-zinc-800", "text-zinc-300")
$text = $text.Replace("border-zinc-900/10", "border-white/5")
$text = $text.Replace("border-zinc-900/20", "border-white/10")
$text = $text.Replace("bg-white/95", "bg-black/95")
$text = $text.Replace("bg-white/90", "bg-black/90")
$text = $text.Replace("bg-zinc-100/80", "bg-zinc-900/50")
$text = $text.Replace("hover:text-zinc-900", "hover:text-white")
$text = $text.Replace("hover:border-zinc-900", "hover:border-white")
$text = $text.Replace("border-l-2 border-transparent bg-white", "border-l-2 border-transparent bg-dark")
$text = $text.Replace("bg-accent-blue text-white", "bg-accent-blue text-white") # No change needed here usually, but just in case
$text = $text.Replace("dark: '#F7F5F0'", "dark: '#1e293b'")
$text = $text.Replace("'dark-alt': '#EBE7DD'", "'dark-alt': '#334155'")

[System.IO.File]::WriteAllText("index.html", $text, [System.Text.Encoding]::UTF8)

$css = [System.IO.File]::ReadAllText("style.css", [System.Text.Encoding]::UTF8)
$css = $css.Replace("--dark: #F7F5F0;", "--dark: #1e293b;")
$css = $css.Replace("--dark-alt: #EBE7DD;", "--dark-alt: #334155;")
$css = $css.Replace("--dark-card: #FFFFFF;", "--dark-card: #475569;")
$css = $css.Replace("color: #1a202c;", "color: #ffffff;")
$css = $css.Replace("rgba(255, 255, 255, 0.9) 0%, rgba(247, 245, 240, 0.9)", "rgba(51, 65, 85, 0.7) 0%, rgba(71, 85, 105, 0.7)")
$css = $css.Replace("rgba(247, 245, 240, 0.4) 0%, rgba(247, 245, 240, 1)", "rgba(30, 41, 59, 0.2) 0%, rgba(30, 41, 59, 1)")
[System.IO.File]::WriteAllText("style.css", $css, [System.Text.Encoding]::UTF8)
