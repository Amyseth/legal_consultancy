import os

html_file = 'index.html'
with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

replacements = {
    "text-white": "text-zinc-900",
    "text-gray-300": "text-zinc-700",
    "text-gray-400": "text-zinc-600",
    "text-zinc-400": "text-zinc-600",
    "text-zinc-300": "text-zinc-800",
    "text-zinc-500": "text-zinc-600",
    "border-white/5": "border-zinc-900/10",
    "border-white/10": "border-zinc-900/20",
    "bg-black/95": "bg-white/95",
    "bg-black/90": "bg-white/90",
    "bg-zinc-900/50": "bg-zinc-100/80",
    "bg-zinc-950/80": "bg-white/90",
    "hover:text-white": "hover:text-zinc-900",
    "dark: '#0f172a'": "dark: '#F7F5F0'",
    "'dark-alt': '#1e293b'": "'dark-alt': '#EBE7DD'",
    "hover:border-white": "hover:border-zinc-900",
    "border-l-2 border-transparent bg-dark": "border-l-2 border-transparent bg-white",
    "text-zinc-800": "text-zinc-300",  # Number 01, 02
}

for old, new in replacements.items():
    content = content.replace(old, new)

content = content.replace('bg-accent-blue text-zinc-900', 'bg-accent-blue text-white')
content = content.replace('text-zinc-900 w-7 h-7', 'text-white w-7 h-7')
content = content.replace('bg-jali text-zinc-900', 'bg-jali text-zinc-900')

with open(html_file, 'w', encoding='utf-8') as f:
    f.write(content)
print('Done updating index.html')
