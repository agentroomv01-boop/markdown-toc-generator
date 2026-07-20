# markdown-toc fish completion
# To install: copy to ~/.config/fish/completions/markdown-toc.fish

__fish_markdown_toc_complete() {
    set -l cmd (commandline -opc)
    set -l args (commandline -opc)
    set -l last_arg $args[-1]

    switch $last_arg
        case --pattern
            echo "*.md"
            echo "*.markdown"
            echo "*.txt"
        case --min-level --max-level
            echo 1
            echo 2
            echo 3
            echo 4
            echo 5
            echo 6
        case '*'
            # Complete with .md files
            complete -f -c markdown-toc -g "*.md"
    end
}

complete -c markdown-toc -f -a "(__fish_markdown_toc_complete)" \
    -s r -l recursive -d "Process directories recursively" \
    -l pattern -d "File pattern" -r \
    -l min-level -d "Minimum heading level" -r \
    -l max-level -d "Maximum heading level" -r \
    -l dry-run -d "Preview changes without writing" \
    -l remove -d "Remove existing TOC instead of updating" \
    -l preview -d "Show generated TOC for first file without writing" \
    -h -l help -d "Show help message" \
    -l version -d "Show version"