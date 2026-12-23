# FES port

This fork builds Arkanoid (arcade) for the FES DE25 against the FES MiSTer shell
(fes-system/fes ADR 0011). Upstream: https://github.com/MiSTer-devel/Arcade-Arkanoid_MiSTer. The `master` branch mirrors
upstream; port work is on `fes`. Port files live under `fes/`; every edit to
an upstream file is marked `FES:` with its reason.

## Changes from upstream

- `rtl/ram_rom/spram.sv` and `rtl/ram_rom/dpram_dc.sv` are new inferred RAMs
  under GPL-3.0-or-later. Upstream's VHDL files carry no licence, and
  `dpram_dc` wraps an Altera RAM mode that the Agilex 5 does not have. Both
  ports use one clock, as every instance here does.
  `dpram_dc_2w`, in the same file, is for a RAM written from both ports: it
  leaves a read of a word that the other port is writing undefined, as
  upstream's settings did, so that Quartus Pro can use block RAM.
- `rtl/sound/YM2149/vol_table.vhd` is written by `fes/gen_vol_table.py` from
  MAME's model of the YM2149 output, under BSD-3-Clause. Upstream's table
  carries no licence. Levels differ from it by 1.3% of full scale on average
  (RMS) and 7.5% at most, so the mix is close but not identical.
- `rtl/sound/YM2149/ym2149.vhd` loads its registers on the system clock, one
  clock after upstream does. Upstream clocks them with the bus strobes and
  loads the envelope asynchronously, neither of which can be timed. A write to
  the envelope shape register now starts the envelope from the shape written,
  as the chip does. Upstream starts it from the shape before the write.
- `rtl/Arkanoid.sv` registers its sound output. The pause mute carries the
  shell's reset, which otherwise runs into the shell's own sound registers.
- The "60Hz Adjust" option is gone, with its PLL retuning. It sped the game up
  by 1.4% for screens that need exactly 60 Hz. FES shows the native rate.
  `rtl/jtframe_frac_cen.v` served only that option and is removed.
- `Arcade-Arkanoid.sv` declares the spinner registers outside their always
  block. Quartus Pro applies the initial value of a variable declared inside
  one on every clock, which would hold the paddle still.
- `Arcade-Arkanoid.sv` takes emu's ports from `sys/emu_ports.vh`, as newer
  upstream cores do. Upstream lists an older set by hand.
- `Arcade-Arkanoid.sv`, `rtl/Arkanoid.sv` and `rtl/hiscore.v` declare a few
  signals before their first use, because Quartus Pro refuses or mistypes them
  otherwise.
- `rtl/cpu/T80/T80.vhd` spells out a nine-bit mask that upstream wrote with
  four bits, and `T80s.vhd` instantiates with `entity work.T80`.

The FES shell supplies `arcade_video`, `arcade_sync_fix` and `screen_rotate`,
and FES turns the picture itself, so upstream's `sys/` versions and its DDR3
framebuffer are not built.

FES sends the core digital pad controls only, so the paddle moves with left and
right, and faster with the second button. Upstream also takes a mouse or spinner.

High scores are not saved on FES yet. ROM sets are never part of this
repository; the player supplies them.
