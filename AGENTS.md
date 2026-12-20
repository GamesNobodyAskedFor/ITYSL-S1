# SNES playtesting

Before delivering changes to a playable level, rebuild with `./build-season-1` and load the newly built ROM from a fresh start in Mesen. Reload the ROM if Mesen already has it open.

Play every affected level from its normal entry through the win screen using regular controller inputs. Mesen controller scripts can make the check repeatable. Keep at least one winning route that can be described using visible cues. Try early and late inputs at the toughest obstacles to check that success has a reasonable timing window. Trigger a loss and verify that retry returns to a playable state.

Check that the player, hazards, and important visual cues render during play. Note what you actually completed in Mesen and call out any difficulty or presentation that still needs a human playtest.
