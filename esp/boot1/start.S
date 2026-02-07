.section .entry, "ax"
.align 4
.global _start

_start:
	/* Init stack pointer */
	movi a1, _stack_top

	/* Call .c code */
	call0 boot_main

1:
	j 1b