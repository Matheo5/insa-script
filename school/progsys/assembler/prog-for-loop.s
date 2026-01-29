	.section	__TEXT,__text,regular,pure_instructions
	.build_version macos, 26, 0	sdk_version 26, 2
	.globl	_prog_with_loop                 ; -- Begin function prog_with_loop
	.p2align	2
_prog_with_loop:                        ; @prog_with_loop
	.cfi_startproc
; %bb.0:
	sub	sp, sp, #16						; Alloue 16 octets sur la pile pour les variables locales (a et b).
	.cfi_def_cfa_offset 16				; Met à jour l'information de débogage pour la pile.
	mov	w8, #2                          ; Place la valeur 2 dans le registre w8
	str	w8, [sp, #12]					; Stocke w8 à l'adresse [sp + 12] (variable 'a')
	str	wzr, [sp, #8]					
	b	LBB0_1							; Branchement à l'adresse du label LBB0_1
LBB0_1:                                 ; =>This Inner Loop Header: Depth=1
	ldr	w8, [sp, #8]					; Charge à [sp + 8] dans le registre w9.
	ldr	w9, [sp, #12]					; Charge la valeur de 'a' (à [sp + 12]) dans le registre w9.
	subs	w8, w8, w9
	b.ge	LBB0_4						; Si i >= a, branchement à LBB0_4
	b	LBB0_2							; Branchement à l'adresse du label LBB0_1
LBB0_2:                                 ;   in Loop: Header=BB0_1 Depth=1
	ldr	w9, [sp, #8]					; Charge la valeur à [sp + 8] dans le registre w9.
	ldr	w8, [sp, #12]					; Charge la valeur à [sp + 12] dans le registre w9.
	add	w8, w8, w9						; Ajout valeur de w9 à w8
	str	w8, [sp, #12]					; Stocke w8 à l'adresse [sp + 12] (variable 'a')
	b	LBB0_3							; Branchement à LBB0_3
LBB0_3:                                 ;   in Loop: Header=BB0_1 Depth=1
	ldr	w8, [sp, #8]
	add	w8, w8, #1
	str	w8, [sp, #8]
	b	LBB0_1
LBB0_4:
	ldr	w0, [sp, #12]
	add	sp, sp, #16
	ret
	.cfi_endproc
                                        ; -- End function
.subsections_via_symbols
