# .bashrc

# Source global definitions
if [ -f /etc/bashrc ]; then
    . /etc/bashrc
fi

# User specific environment
if ! [[ "$PATH" =~ "$HOME/.local/bin:$HOME/bin:" ]]; then
    PATH="$HOME/.local/bin:$HOME/bin:$PATH"
fi
export PATH

# User specific aliases and functions
if [ -d ~/.bashrc.d ]; then
    for rc in ~/.bashrc.d/*; do
        if [ -f "$rc" ]; then
            . "$rc"
        fi
    done
fi
unset rc

PS1='\[\e[38;2;137;226;52m\]\w\[\e[0m\] '

# Add this to ~/.bashrc if not already present
if [ -f /usr/share/bash-completion/bash_completion ]; then
    . /usr/share/bash-completion/bash_completion
fi

eval "$(zoxide init bash)"
eval $(thefuck --alias)
eval $(thefuck --alias fk)

# Press Ctrl+R for interactive reverse search
[ -f /usr/share/doc/fzf/examples/key-bindings.bash ] && source /usr/share/doc/fzf/examples/key-bindings.bash

# Use fzf for Ctrl+R reverse search
__fzf_history__() {
  local selected
  selected=$(HISTTIMEFORMAT= history | fzf +s --tac --no-sort --height=40% --reverse --query "$READLINE_LINE")
  if [ -n "$selected" ]; then
    READLINE_LINE=$(echo "$selected" | sed 's/ *[0-9]* *//')
    READLINE_POINT=${#READLINE_LINE}
  fi
}
bind -x '"\C-r": __fzf_history__'
bind '"\t":menu-complete'

# Initialize Oh My Posh
eval "$(oh-my-posh init bash --config ~/.wopian.omp.json)"

export PATH="$HOME/.cargo/bin:$PATH"
export PATH=/opt/platform-tools:$PATH

# Tilix VTE integration
source /etc/profile.d/vte.sh