.section .entry.text
.global _start
.type _start, @function

_start:
    /* stack */
    movi a1, 0x3FFE8000

    call0 app_main

1:
    j 1b
