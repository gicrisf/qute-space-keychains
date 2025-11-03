# qute_space_keychains.py
# Space-centered keybindings for qutebrowser
#
# Usage in your config.py:
#   config.source('path/to/qute_space_keychains.py')
#
# This file expects `config` and `c` to be in scope (provided by qutebrowser)
#
# Repository: https://github.com/gicrisf/qute-space-keychains
# Author: Giovanni Crisalfi
# License: MIT

# Core Setup

# Free up Space key in caret mode (selection toggle is already on 'v')
config.unbind('<Space>', mode="caret")

# Emacs-style command launcher (M-x)
config.bind('<Alt-x>', 'set-cmd-text :')

# Tab management

# Unbind conflicting defaults
config.unbind('d')      # Used for tab-close in qutebrowser
config.unbind('J')      # Used for tab-next in qutebrowser
config.unbind('K')      # Used for tab-prev in qutebrowser
config.unbind('gC')     # Used for tab-clone in qutebrowser
config.unbind('gt')     # Used for tab-select in qutebrowser
config.unbind('co')     # Used for tab-only in qutebrowser
config.unbind('<Ctrl-p>')  # Used for tab-pin in qutebrowser
config.unbind('T')      # Used for tab-focus in qutebrowser

# Inspired by Doom Emacs buffer commands
# <Space>t would be correct but uncomfortable
# Imagine a tab is an emacs buffer
config.bind('<Space>bd', 'tab-close')                       # Like kill-buffer (SPC b d)
config.bind('<Space>bn', 'tab-next')                        # Like next-buffer (SPC b n)
config.bind('<Space>bp', 'tab-prev')                        # Like previous-buffer (SPC b p)
config.bind('<Space>bc', 'tab-clone')                       # Like clone-indirect-buffer
config.bind('<Space>bi', 'tab-select')                      # Like ibuffer (SPC b i)
config.bind('<Space>bZ', 'tab-only')                        # Like kill-other-buffers (SPC b O)
config.bind('<Space>bk', 'back')                            # Go back in history (falls back like kill-buffer)
config.bind('<Space>p', 'tab-pin')                          # Pin/unpin tab
config.bind('<Space>t', 'set-cmd-text -sr :tab-focus')      # Focus specific tab

# Page Operations (Space + f)
# <Space>p would be correct but uncomfortable
# Imagine a page is a file
config.bind('<Space>ff', 'set-cmd-text -s :open')           # Like find-file (SPC f f)

# History and Bookmarks

# Unbind conflicting defaults
config.unbind('Sb')     # bookmark-list --jump
config.unbind('Sq')     # bookmark-list (no jump)
config.unbind('Sh')     # history

config.bind('<Space><Return>', 'bookmark-list --jump')      # Quick bookmark access
config.bind('<Space>h', 'history')                          # Browse history

# Safer reload
# Prevents accidental reloads when typing in normal mode
config.unbind('r')
config.bind('<Space>rr', 'reload')

# Record/stop macro
config.unbind('q')
config.bind('<Space>q', 'macro-record')

# Sessions (Space + s)
config.bind('<Space>ss', 'set-cmd-text -s :session-save')   # Save session
config.bind('<Space>sl', 'set-cmd-text -s :session-load')   # Load session
config.bind('<Space>sd', 'set-cmd-text -s :session-delete') # Delete session

# Command Mode Navigation
# Vim-style navigation in command completion (like Doom's vertico/ivy)
config.bind('<Ctrl-j>', 'completion-item-focus --history next', mode="command")
config.bind('<Ctrl-k>', 'completion-item-focus --history prev', mode="command")
