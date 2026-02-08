.section .entry
.global _start
.type _start, @function

_start:
    /* désactiver watchdog RTC */
    .extern _estack
    movi a1, _estack
      /* RTC_CNTL_BASE */
    movi a3, 0
    s32i a3, a2, 0x8C          /* RTC_CNTL_WDTCONFIG0 */

    /* stack */
    movi a1, 0x3FFE8000

    call0 boot_main

1:
    j 1b
