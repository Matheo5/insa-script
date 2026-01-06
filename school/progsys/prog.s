	.section	__TEXT,__text,regular,pure_instructions
	.build_version macos, 26, 0	sdk_version 26, 2
	.globl	_prog                           ; -- Begin function prog
	.p2align	2
_prog:                                  ; @prog
	.cfi_startproc
; %bb.0:
	sub	sp, sp, #16
	.cfi_def_cfa_offset 16
	mov	w8, #2                          ; =0x2
	str	w8, [sp, #12]
	mov	w8, #1                          ; =0x1
	str	w8, [sp, #8]
	ldr	w9, [sp, #12]
	ldr	w8, [sp, #8]
	add	w8, w8, w9
	str	w8, [sp, #8]
	ldr	w0, [sp, #12]
	add	sp, sp, #16
	ret
	.cfi_endproc
                                        ; -- End function
.subsections_via_symbols
