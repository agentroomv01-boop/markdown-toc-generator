# markdown-toc bash completion
# To install: source this file or copy to /etc/bash_completion.d/

_markdown_toc_completions() {
    local cur prev opts
    COMPREPLY=()
    cur="${COMP_WORDS[COMP_CWORD]}"
    prev="${COMP_WORDS[COMP_CWORD-1]}"
    opts="-r --recursive --pattern --min-level --max-level --dry-run --remove --preview -h --help --version"

    case "${prev}" in
        --pattern)
            COMPREPLY=( $(compgen -W "*.md *.markdown *.txt" -- ${cur}) )
            return 0
            ;;
        --min-level|--max-level)
            COMPREPLY=( $(compgen -W "1 2 3 4 5 6" -- ${cur}) )
            return 0
            ;;
    esac

    if [[ ${cur} == -* ]]; then
        COMPREPLY=( $(compgen -W "${opts}" -- ${cur}) )
    else
        COMPREPLY=( $(compgen -f -X "!*.md" -- ${cur}) )
    fi
}

complete -F _markdown_toc_completions markdown-toc
complete -F _markdown_toc_completions toc_gen.py