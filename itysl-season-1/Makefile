export ROMNAME := itysl_season_1
export ROMTITLE := ITYSL SEASON 1 GAME
CARTRIDGETYPE := 02
SRAMSIZE := 01
ROMBANKS := 128
ROMSIZE := 0C

include $(PVSNESLIB_HOME)/devkitsnes/snes_rules

.PHONY: all
all: buildWithSummary
buildActual: $(OBJS) $(ROMNAME).sfc
