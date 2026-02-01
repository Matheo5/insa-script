ENTRY(_start)

/* ESP32 Memory (simplified) */
MEMORY
{
	IRAM (rx) : ORIGIN = 0x40080000, LENGTH = 128K
	DRAM (rx) : ORIGIN = 0x3FFB0000, LENGTH = 128K
}

SECTIONS
{
	/* Execute code */
	.entry :
	{
		*(.entry)
	} > IRAM

	.text :
	{
		*(.data*)
	} > DRAM

	/* Non initialized Data */
	.bas :
	{
		*(.bss*)
		*(COMMON)
	} > DRAM

	/* End DRAM Stack */
	. = ORIGIN(DRAM) + LENGTH(DRAM);
	_stack_top = .;
}