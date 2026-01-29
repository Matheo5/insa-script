	.section	__TEXT,__text,regular,pure_instructions
	.build_version macos, 26, 0	sdk_version 26, 2
	.globl	_prog_with_if                   ; -- Begin function prog_with_if
	.p2align	2
_prog_with_if:                          ; @prog_with_if
	.cfi_startproc
; %bb.0:
	sub	sp, sp, #16			; Alloue 16 octets sur la pile pour les variables locales (a et b).
	.cfi_def_cfa_offset 16	; Met à jour l'information de débogage pour la pite
	str	w0, [sp, #8]		; Stocke w0 ()
	ldr	w8, [sp, #8]
	subs	w8, w8, #10
	b.le	LBB0_2
	b	LBB0_1
LBB0_1:
	ldr	w8, [sp, #8]
	add	w8, w8, #1
	str	w8, [sp, #12]
	b	LBB0_3
LBB0_2:
	ldr	w8, [sp, #8]
	subs	w8, w8, #1
	str	w8, [sp, #12]
	b	LBB0_3
LBB0_3:
	ldr	w0, [sp, #12]
	add	sp, sp, #16
	ret
	.cfi_endproc
                                        ; -- End function
.subsections_via_symbols
