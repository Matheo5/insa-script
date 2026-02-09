.section .entry
.global _start
.type _start, @function

_start:
    /* Désactiver le watchdog RTC */
    movi a2, 0x3ff48000        /* RTC_CNTL_BASE */
    movi a3, 0
    s32i a3, a2, 0x8C          /* RTC_CNTL_WDTCONFIG0 */

    /* Initialiser la stack */
    movi a1, 0x3FFE8000

    /* Entrer dans le C */
    call0 boot_main

1:
    j 1b
