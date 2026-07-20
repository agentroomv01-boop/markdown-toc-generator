# markdown-toc zsh completion
# To install: copy to ~/.zsh/completions/_markdown-toc and add to fpath

#compdef markdown-toc toc_gen.py

_markdown_toc() {
    local -a options
    local -a files
    options=(
        '(-r --recursive)'{-r,--recursive}'[Process directories recursively]'
        '--pattern=[File pattern]:pattern: _files -g "*.md"'
        '--min-level=[Minimum heading level]:level: (1 2 3 4 5 6)'
        '--max-level=[Maximum heading level]:level: (1 2 3 4 5 6)'
        '(--dry-run)'--dry-run'[Preview changes without writing]'
        '(--remove)'--remove'[Remove existing TOC instead of updating]'
        '(--preview)'--preview'[Show generated TOC for first file without writing]'
        '(-h --help)'{-h,--help}'[Show help message]'
        '--version[Show version]'
    )
    _arguments -C -s "${options[@]}" \
        '*:files:_files -g "*.md"' \
        && return 0
    return 1
}

_markdown_toc "$@"