#include <snes.h>
#include <string.h>

extern u8 room_tiles, room_tiles_end, room_map, office_map, menu_map, room_palette;
extern u8 runner_tiles, runner_tiles_end, runner_palette, bedroom_map, title_palette, turbo_palette, ad_palette, signal_tiles;

extern u8 gp_panoramas, booth_tiles, booth_tiles_end, booth_pass, booth_fail;
extern u8 focus_tiles, focus_tiles_end, focus_map, gp_scroll, gp_sprites, gp_motion, gp_prototype, gp_colors, gp_skies, gp_kerbs, gp_night, gp_verge, traffic_paint, nacho_tiles, nacho_tiles_end, nacho_map, house_close_map, second_platter, house_sprites, house_colors;
extern const u8 gp_curve_index[], gp_markers[], gp_finish_frames[];
extern const s8 gp_curve_offsets[], gp_course_curve[];
extern const u16 gp_finish_offsets[];
extern u8 run_extra;
extern u8 baby_tiles_0,baby_tiles_0_end,baby_map_0;
extern u8 baby_tiles_1,baby_tiles_1_end,baby_map_1;
extern u8 baby_tiles_2,baby_tiles_2_end,baby_map_2;
extern u8 refill_tiles, refill_tiles_end;
extern u8 mud_deck0, mud_deck0_end, mud_deck1, mud_deck1_end, mud_deck2, mud_deck2_end, mud_deck3, mud_deck3_end, mud_deck4, mud_deck4_end;
extern u8  mud_room_one, mud_room_two, mud_room_three, mud_room_four, mud_room_five;
extern u8 mud_runner, mud_runner_end, mud_palette, wife_palette, cafe_cup, cafe_map, cafe_seated, cafe_tiles, cafe_tiles_end, slate_map, slate_tiles, slate_tiles_end;
extern u8 espresso_tiles, espresso_tiles_end, espresso_maps;
extern u8 pull_sheet, door_tiles, door_tiles_end, door_calm, door_strain, door_drool, door_open, door_palette;

#include "cues.h"
extern u8 SOUNDBANK__0, SOUNDBANK__1;
extern u8 biker_town_tiles,biker_town_tiles_end,biker_town_map,biker_town_colors;
extern u8 carol_tiles,carol_tiles_end,carol_maps,carol_colors,carol_objs,carol_extra,carol_paint;
extern u8 pink_scroll,pink_blush,pink_tiles,pink_tiles_end,pink_maps,pink_colors,pink_objs,pink_paint,pink_family;
extern u8 wig_lock,wig_tiles,wig_tiles_end,wig_map,wig_colors,wig_objs,wig_extra,wig_paint;
extern u8 tug_tiles,tug_tiles_end,tug_map,tug_colors,tug_objs,tug_extra,tug_paint,tug_ink,tug_notes;
extern u8 hog_ink,hog_arrow,hog_tiles,hog_tiles_end,hog_map,hog_colors,hog_objs,hog_food,hog_paint;
extern u8 gallery_two_tiles,gallery_two_tiles_end,gallery_two_map;
extern u8 gallery_tiles,gallery_tiles_end,gallery_map,gallery_colors,gallery_icons,gallery_ink;
extern u8 biker_objs,biker_colors,biker_scroll;

enum {
    ROOM_TILES = 0x0000, DOOR_DROOL_MAP = 0x1c00, DOOR_TILES = 0x4000,
    DOOR_CALM_MAP = 0x6400, DOOR_STRAIN_MAP = 0x6c00, DOOR_OPEN_MAP = 0x7c00,
    COURSE_MAP = 0x5800,
    MENU_MAP = 0x6000, ROOM_MAP = 0x7000, OFFICE_MAP = 0x7400, BEDROOM_MAP = 0x7800,
    TRACK_BACK = 118, TRACK_FRONT = 166, FINISH_X = 496
};

struct Obstacle { s16 left, right, back, front, clearance; };
#include "obstacles.h"

static s16 crewLead;
static s16 playerY, camera;
enum { FREE_RUN, WARNING, INSPECTION, WING_COUNT = 6, WING_DISTANCE = FINISH_X - 16, BATHROOM_X = WING_COUNT * WING_DISTANCE + 16 };
static u8 wing, courseIndex, signal, gloveNeeded;
static u16 signalTimer;
extern u8 course_0, wing_tiles_0, wing_tiles_0_end;
extern u8 course_1, wing_tiles_1, wing_tiles_1_end;
extern u8 course_2, wing_tiles_2, wing_tiles_2_end;
extern u8 course_3, wing_tiles_3, wing_tiles_3_end;
extern u8 course_4, wing_tiles_4, wing_tiles_4_end;
extern u8 course_5, wing_tiles_5, wing_tiles_5_end;
extern u8 cup_colors;
extern u8 course_6, wing_tiles_6, wing_tiles_6_end;
extern u8 course_7, wing_tiles_7, wing_tiles_7_end;
extern u8 course_8, wing_tiles_8, wing_tiles_8_end;
extern u8 course_9, wing_tiles_9, wing_tiles_9_end;
extern u8 course_10, wing_tiles_10, wing_tiles_10_end;
extern u8 course_11, wing_tiles_11, wing_tiles_11_end;
struct Wing { u8 *map, *tiles, *end; const char *name; u8 green, warning, red; };
static const struct Wing wings[] = {
    {&course_0, &wing_tiles_0, &wing_tiles_0_end, "1/6  KITCHEN", 123, 42, 100},
    {&course_1, &wing_tiles_1, &wing_tiles_1_end, "2/6  SUNROOM", 104, 39, 114},
    {&course_2, &wing_tiles_2, &wing_tiles_2_end, "3/6  LIBRARY", 112, 36, 95},
    {&course_3, &wing_tiles_3, &wing_tiles_3_end, "4/6  LAUNDRY", 112, 40, 85},
    {&course_4, &wing_tiles_4, &wing_tiles_4_end, "5/6  LEAKY BASEMENT", 100, 40, 88},
    {&course_5, &wing_tiles_5, &wing_tiles_5_end, "6/6  BATHROOM FINISH", 94, 34, 104},
    {&course_6, &wing_tiles_6, &wing_tiles_6_end, "1/6  THE SUBURBS", 0, 0, 0},
    {&course_7, &wing_tiles_7, &wing_tiles_7_end, "2/6  CITY PARK", 0, 0, 0},
    {&course_8, &wing_tiles_8, &wing_tiles_8_end, "3/6  MAIN STREET", 0, 0, 0},
    {&course_9, &wing_tiles_9, &wing_tiles_9_end, "4/6  FACTORY ROW", 0, 0, 0},
    {&course_10, &wing_tiles_10, &wing_tiles_10_end, "5/6  THE GRANDSTAND", 0, 0, 0},
    {&course_11, &wing_tiles_11, &wing_tiles_11_end, "6/6  PORTABLE FINISH", 0, 0, 0},
};

enum Phase { MENU, LEVEL_CARD, CAFE, TURBO_BRIEF, RACE, ART_BOOKS, RESULTS, DOOR_PLAY, DOOR_WIN, DOOR_LOSS, MUD_PLAY, MUD_WIN, MUD_LOSS, BABY_READY, BABY_ESCAPE, BABY_WIN, BABY_LOSS, FOCUS_PLAY, FOCUS_WIN, FOCUS_LOSS, NACHO_PLAY, NACHO_WIN, NACHO_LOSS, LEVEL_SELECT, BIKE_PLAY, BIKE_WIN, BIKE_LOSS, HOG_PLAY, HOG_WIN, HOG_LOSS, TUG_PLAY, TUG_WIN, TUG_LOSS, WIG_PLAY, WIG_WIN, WIG_LOSS, PINK_PLAY, PINK_WIN, PINK_LOSS, CAROL_PLAY, CAROL_WIN, CAROL_LOSS, DOG_PLAY, DOG_WIN, DOG_LOSS };
enum {
    CHARACTER_WIDTH = 32, CHARACTER_HEIGHT = 32, CHARACTER_TILE_STRIDE = 64,
    STRIDE_TILE = 4, VAULT_TILE = 8, POSE_TILE = 12, SHADOW_TILE = 192
};

static u8 phase, facingLeft;
static u16 frame;
static s16 playerX, height, velocity;
static char textLine[32];
enum {
    TURBO_TEAM, BOTH_WAYS, MUDPIES, BABY_OF_THE_YEAR, FOCUS_GROUP, NACHOS, BIKER, HOG, TUG, WILSON, PINK, CAROL, HOT_DOG, SKETCH_COUNT,
};
static u8 selection;

// Save v4 appends little-endian personal bests to the v3 campaign header.
// Append levels in release order. A completed campaign points one past the
// current finale so Continue automatically picks up the first new level.
enum { SAVE_VERSION=4, NEXT_LEVEL=2, CLEARS=3, SAVE_LEVELS=64, GALLERY_COLS=4, GALLERY_SIZE=8 };
typedef char GalleryCapacityCheck[SKETCH_COUNT<=2*GALLERY_SIZE ? 1 : -1];
typedef char SaveCapacityCheck[SKETCH_COUNT<=SAVE_LEVELS ? 1 : -1];
enum { BESTS=CLEARS+SAVE_LEVELS/8 };
static u8 saveData[BESTS+2*SAVE_LEVELS];
static u16 runScore;
static u8 scorePending, newBest;
static u16 scoreForLevel(void);
static u16 bestScore(u8 id)
{
    u8 pos=BESTS+2*id;
    return saveData[pos]+((u16)saveData[pos+1]<<8);
}

static u8 cleared(u8 level)
{
    return saveData[CLEARS+(level>>3)] & (1<<(level&7));
}

static u8 canContinue(void)
{
    return saveData[NEXT_LEVEL] && saveData[NEXT_LEVEL]<SKETCH_COUNT;
}

static void loadProgress(void)
{
    u8 flags=0, next=0, i;
    consoleLoadSram(saveData, sizeof(saveData));
    if (saveData[0]=='S')
    {
        if (saveData[1]==SAVE_VERSION && saveData[NEXT_LEVEL]<=SAVE_LEVELS) return;
        if (saveData[1]==3 && saveData[NEXT_LEVEL]<=SAVE_LEVELS)
        {
            for (i=BESTS;i<sizeof(saveData);++i) saveData[i]=0;
            saveData[1]=SAVE_VERSION;
            return;
        }
        if (saveData[1]==1 || (saveData[1]==2 && saveData[3]<6))
        {
            // V1 stored just a mask. V2 used zero for both a fresh start
            // and the end of the six-level campaign.
            flags=saveData[2]&63;
            if (saveData[1]==1)
            {
                while (next<6 && (flags&(1<<next))) ++next;
            }
            else
            {
                next=saveData[3];
                if (!next && flags==63) next=6;
            }
        }
    }
    saveData[0]='S';
    saveData[1]=SAVE_VERSION;
    saveData[NEXT_LEVEL]=next;
    saveData[CLEARS]=flags;
    for (i=CLEARS+1;i<sizeof(saveData);++i) saveData[i]=0;
    // Commit on the next campaign write or record. Browsing leaves SRAM alone.
}

enum { DOOR_GOAL = 24, DOOR_SECONDS = 8 };
static u8 doorTaps, doorSeconds, doorClock, doorRound, doorRest;

static void line(u8 row, const char *message)
{
    u8 i = 0;
    while (*message && i < 30)
        textLine[i++] = *message++;
    while (i < 30)
        textLine[i++] = ' ';
    textLine[i] = 0;
    consoleDrawText(1, row, "%s", textLine);
}

static void card(const char *title, const char *prompt, const char *hint)
{
    line(2, title);
    line(22, prompt);
    line(24, hint);
}

// Finish sprites are packed from this OAM byte offset after the traffic and pickups.
enum { GP_FINISH_OAM=184 };
static u16 gpFinishEnd;
static u8 gpFinishDepth;
static void hideGPFinishFrom(u16 slot)
{
    u16 i;
    for (i=slot;i<gpFinishEnd;i+=4) oamMemory[i+1]=240;
    gpFinishEnd=slot;
}

static void resetScene(void)
{
    u8 i;
    line(1,"");
    if (phase>=TUG_PLAY)
    {
        spcSetModuleVolume(255);
        oamInitGfxAttr(0x2000,OBJ_SIZE8_L32);
    }
    if (phase>=BIKE_PLAY)
    {
        REG_HDMAEN=0;
        setScreenOff();
        bgSetScroll(1,0,0);
        if (phase>=PINK_PLAY && phase<=PINK_LOSS)
        {
            dmaCopyVram(&menu_map,MENU_MAP,2048);
            dmaCopyVram(&door_calm,DOOR_CALM_MAP,2048);
        }
        if (phase>=PINK_PLAY) dmaCopyVram(&bedroom_map,BEDROOM_MAP,2048);
        dmaCopyVram(&room_map,ROOM_MAP,2048);
        dmaCopyVram(&office_map,OFFICE_MAP,2048);
        dmaCopyVram(&runner_tiles,0x2000,&runner_tiles_end-&runner_tiles);
        dmaCopyCGram(&ad_palette,48,32);
        for (i=0;i<=100;i+=4) oamSetEx(i,OBJ_SMALL,OBJ_HIDE);
        setScreenOn();
    }
    if (phase>=HOG_PLAY && phase<=HOG_LOSS)
        for (i=64;i<=180;i+=4) oamSetEx(i,OBJ_SMALL,OBJ_HIDE);
    if (phase>=FOCUS_PLAY && phase<=FOCUS_LOSS)
    {
        REG_HDMAEN=0;
        hideGPFinishFrom(GP_FINISH_OAM);
        for (i=40;i<=180;i+=4) oamSetEx(i,OBJ_SMALL,OBJ_HIDE);
    }
    if (phase>=BABY_READY && phase<=BABY_LOSS)
        for (i=40;i<=108;i+=4) oamSetEx(i,OBJ_SMALL,OBJ_HIDE);
    if (phase>=NACHO_PLAY && phase<=NACHO_LOSS)
        for (i=40;i<=72;i+=4) oamSetEx(i,OBJ_SMALL,OBJ_HIDE);
    if ((phase>=DOOR_PLAY && phase<=DOOR_LOSS) || (phase>=NACHO_PLAY && phase<=NACHO_LOSS) || (phase>=FOCUS_PLAY && phase<=FOCUS_LOSS) || (phase >= BABY_READY && phase <= BABY_LOSS) || (phase >= MUD_PLAY && phase <= MUD_LOSS))
    {
        setScreenOff();
        dmaCopyVram(&runner_tiles, 0x2000, &runner_tiles_end - &runner_tiles);
        setScreenOn();
    }
    for (i = 0; i <= 56; i += 4)
        oamSetEx(i, OBJ_SMALL, OBJ_HIDE);
    phase = MENU;
    line(21, "");
}

enum TitleOption { START_NEW, CONTINUE_GAME, SELECT_LEVEL, TITLE_OPTIONS };
static u8 titleOption, replaying;

static void drawTitleOptions(void)
{
    line(21, titleOption == START_NEW ? "        > START NEW" : "          START NEW");
    if (saveData[NEXT_LEVEL]==SKETCH_COUNT)
        line(23,"          SEASON CLEAR!");
    else if (!canContinue())
        line(23, titleOption == CONTINUE_GAME ? "        > CONTINUE (NO SAVE)" : "          CONTINUE (NO SAVE)");
    else
        line(23, titleOption == CONTINUE_GAME ? "        > CONTINUE" : "          CONTINUE");
    line(25, titleOption == SELECT_LEVEL ? "        > LEVEL SELECT" : "          LEVEL SELECT");
}

static void showMenu(void)
{
    spcStop();
    resetScene();
    bgSetGfxPtr(1, ROOM_TILES);
    bgSetMapPtr(1, MENU_MAP, SC_32x32);
    bgSetScroll(1, 0, 0);
    line(2, "");
    line(4, "");
    line(19, "      SEASON 1 - THE GAME");
    line(22, ""); line(24, ""); line(26, "");
    replaying = 0;
    titleOption = canContinue() ? CONTINUE_GAME : START_NEW;
    drawTitleOptions();
    line(27, "      UP/DOWN   A/START: OK");
}

static void clearMenuText(void)
{
    line(21, ""); line(23, ""); line(25, ""); line(27, "");
    line(26, "");
    line(4, "");
    line(19, "");
}

static void markClear(void)
{
    spcStop();
    spcPlaySound(SFX_WIN);
    runScore=scoreForLevel();
    scorePending=1;
    newBest=runScore>bestScore(selection);
    if (newBest)
    {
        saveData[BESTS+selection*2]=runScore&255;
        saveData[BESTS+selection*2+1]=runScore>>8;
    }
    if (!replaying)
    {
        saveData[CLEARS+(selection>>3)] |= 1<<(selection&7);
        saveData[NEXT_LEVEL] = selection + 1;
    }
    else if (!newBest) return;
    consoleCopySram(saveData, sizeof(saveData));
}

static u16 cafePoints;
static void drawDoorMeter(void)
{
    char meter[] = "PULL [..........]    8 SEC";
    u8 i;
    for (i = 0; i < doorTaps * 10 / DOOR_GOAL; ++i)
        meter[6 + i] = '#';
    meter[21] = '0' + doorSeconds;
    line(21, meter);
}

static void beginCafe(void);

static u8 yank;

static void drawPull(void)
{
    // A fast windup and a slower recoil. Retrigger from the current pull.
    u8 pose=0;
    u8 tile;
    if (phase==DOOR_WIN) pose=3;
    else if (yank)
    {
        pose=yank>12 ? 1 : yank>9 ? 2 : yank>5 ? 3 : yank>2 ? 2 : 1;
        --yank;
    }
    tile=(pose&1)*8+(pose&2)*64;
    oamSet(0,44,94,3,0,0,tile,5);
    oamSet(4,76,94,3,0,0,tile+4,5);
    oamSet(8,44,126,3,0,0,tile+64,5);
    oamSet(12,76,126,3,0,0,tile+68,5);
}

static void beginDoor(void)
{
    setScreenOff();
    yank=0;
    dmaCopyVram(&pull_sheet,0x2000,8192);
    dmaCopyCGram(&door_palette,208,32);
    oamSetEx(0,OBJ_LARGE,OBJ_SHOW);
    oamSetEx(4,OBJ_LARGE,OBJ_SHOW);
    oamSetEx(8,OBJ_LARGE,OBJ_SHOW);
    oamSetEx(12,OBJ_LARGE,OBJ_SHOW);
    dmaCopyVram(&door_tiles, DOOR_TILES, &door_tiles_end - &door_tiles);
    dmaCopyVram(&door_open, DOOR_OPEN_MAP, 2048);
    bgSetGfxPtr(1, DOOR_TILES);
    bgSetMapPtr(1, DOOR_CALM_MAP, SC_32x32);
    bgSetScroll(1, 0, 0);
    setScreenOn();
    phase = DOOR_PLAY;
    doorTaps = doorRound = doorRest = 0;
    doorSeconds = DOOR_SECONDS;
    doorClock = snes_fps;
    clearMenuText();
    card("B O T H   W A Y S", "IT'S A PULL DOOR. PROVE IT.", "MASH A OR B     SELECT MENU");
    line(4, "PULL 1/3");
    drawDoorMeter();
}

static void updateDoor(u16 pressed)
{
    u8 before;
    u8 cue = SFX_PULL;
    if (phase != DOOR_PLAY)
    {
        if (pressed & KEY_START)
            beginCafe();
        return;
    }

    bgSetScroll(1,0,0);
    if (doorRest)
    {
        if (--doorRest == 0)
            line(22, doorRound == 1 ? "TRY AGAIN. HE IS WATCHING." : "ONE LAST PULL. MAKE IT COUNT.");
        return;
    }
    before = doorTaps;
    if (pressed & KEY_A)
        ++doorTaps;
    if (pressed & KEY_B)
        ++doorTaps;
    if (doorTaps!=before) yank=yank>5 ? 11 : 15;
    if (doorTaps >= DOOR_GOAL)
    {
        cafePoints += 300*doorSeconds+doorClock;
        if (doorRound < 2)
        {
            ++doorRound;
            doorTaps = 0;
            doorSeconds = DOOR_SECONDS;
            doorClock = snes_fps;
            doorRest = 55;
            line(4, doorRound == 1 ? "PULL 2/3" : "PULL 3/3");
            bgSetMapPtr(1, doorRound == 1 ? DOOR_STRAIN_MAP : DOOR_DROOL_MAP, SC_32x32);
            line(22, doorRound == 1 ? "THE HANDLE RATTLES. HE WAITS." : "THE FRAME STARTS TO SPLIT.");
            spcPlaySound(SFX_HINGE);
            drawDoorMeter();
            return;
        }
        phase = DOOR_WIN;
        markClear();
        bgSetMapPtr(1, DOOR_OPEN_MAP, SC_32x32);
        line(21, "");
        card("B O T H   W A Y S", "DOOR OPEN. FRAME OPTIONAL.", replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
        return;
    }

    if (--doorClock == 0)
    {
        doorClock = snes_fps;
        if (--doorSeconds == 0)
        {
            phase = DOOR_LOSS;
            drawDoorMeter();
            cue = SFX_HIT;
            card("B O T H   W A Y S", "THE INTERVIEWER OPENS IT.", "START: BACK TO COFFEE COUNTER");
        }
    }
    if (before!=doorTaps && phase==DOOR_PLAY)
        bgSetScroll(1,(doorTaps&1) ? doorRound+1 : -1-doorRound,0);
    if (before != doorTaps || phase == DOOR_LOSS)
        spcPlaySound(cue);
    if (phase == DOOR_PLAY && (before != doorTaps || doorClock == snes_fps))
        drawDoorMeter();
}

enum CafeStage { BUY_COFFEE, TAKE_SEAT, INTERVIEW, RESPONSE, FIND_DOOR, BREW_COFFEE };
static u8 cafeStage, question, answer, mistakes, correct;
static s16 cafeX, cafeY;
static u8 cafeFacingLeft, cafeWalking;

static u8 cafeWalkable(s16 x, s16 y)
{
    if (x < 17 || x > 238 || y < 120 || y > 172) return 0;
    if (x < 79 && y < 135) return 0;                   // Service counter
    if (x >= 109 && x <= 189 && y < 155) return 0;      // Window booth and chairs
    return 1;
}

static void walkCafe(u16 held)
{
    s16 x = cafeX, y = cafeY;
    if (held & KEY_LEFT) x -= 2;
    else if (held & KEY_RIGHT) x += 2;
    if (held & KEY_UP) y -= 2;
    else if (held & KEY_DOWN) y += 2;
    if (!cafeWalkable(x, cafeY)) x = cafeX;
    if (!cafeWalkable(x, y)) y = cafeY;
    cafeWalking = x != cafeX || y != cafeY;
    if (x != cafeX) cafeFacingLeft = x < cafeX;
    cafeX = x;
    cafeY = y;
}

struct InterviewQuestion {
    const char *setup, *ask;
    const char *choices[3];
    u8 best;
    const char *hint, *reply;
};
static const struct InterviewQuestion questions[] = {
    {"WE BOOK TWO TEAMS AT TEN.", "BOTH NEED THE ONLY BIG ROOM.",
     {"MOVE BOTH TO ELEVEN", "CHECK WHICH TEAM CAN MOVE", "BUY ANOTHER CLOCK"}, 1,
     "ONE ROOM. ASK WHO CAN MOVE.", "GOOD. THE ROOM STAYS AT TEN."},
    {"A CLIENT MOVED TO PACIFIC.", "THEY WANT NINE THEIR TIME.",
     {"NOON HERE IN NEW YORK", "NINE HERE IN NEW YORK", "SIX HERE IN NEW YORK"}, 0,
     "NEW YORK IS THREE HOURS AHEAD.", "HE SETS HIS WATCH TO NOON."},
    {"THEIR NEW TIME IS CONFIRMED.", "WHO GETS THE UPDATED INVITE?",
     {"JUST OUR MANAGER", "EVERY CLIENT WE HAVE", "EVERYONE ON THAT MEETING"}, 2,
     "THINK OF WHO WILL SHOW UP.", "HE CROSSES OFF REPLY ALL."},
    {"SAME COFFEE YOU JUST BOUGHT.", "HOW MANY CUPS CAN $20 COVER?",
     {"SEVEN. KEEP THE CHANGE.", "SIX. TWO DOLLARS LEFT.", "FIVE. ONE DOLLAR LEFT."}, 1,
     "WHAT DID YOUR CUP COST?", "HE WRITES DOWN SIX COFFEES."},
    {"LAST ONE. THE MEETING ENDS.", "HOW DO YOU CONFIRM NEXT STEPS?",
     {"SEND OWNERS AND DUE DATES", "SEND JUST THE RECORDING", "BOOK THE SAME ROOM AGAIN"}, 0,
     "WHO DOES WHAT, AND BY WHEN?", "HE PUTS HIS PEN DOWN."}
};
#define QUESTION_COUNT (sizeof(questions) / sizeof(questions[0]))

static void clearDialogue(void)
{
    line(18, "");
    line(20, "");
}

static void interviewPrompt(void)
{
    char progress[] = "QUESTION 1/5    STRIKES 0/2";
    const struct InterviewQuestion *q = &questions[question];
    u8 i;
    bgSetMapPtr(1, DOOR_OPEN_MAP, SC_32x32);
    progress[9] += question;
    progress[24] += mistakes;
    line(2, q->setup);
    line(4, q->ask);
    line(18, progress);
    for (i = 0; i < 3; ++i)
    {
        line(20 + i * 2, "");
        consoleDrawText(1, 20 + i * 2, "%s %s", i == answer ? ">" : " ", q->choices[i]);
    }
    line(26, "UP/DOWN: CHOOSE    A: ANSWER");
}

static void cafeMap(u8 *map)
{
    dmaCopyVram(map, DOOR_OPEN_MAP, 2048);
    bgSetGfxPtr(1, DOOR_TILES);
    bgSetMapPtr(1, DOOR_OPEN_MAP, SC_32x32);
    bgSetScroll(1, 0, 0);
    setScreenOn();
}

static void beginCafe(void)
{
    setScreenOff();
    dmaCopyVram(&runner_tiles,0x2000,&runner_tiles_end-&runner_tiles);
    oamSetEx(12,OBJ_SMALL,OBJ_HIDE);
    oamSetEx(4,OBJ_SMALL,OBJ_HIDE);
    dmaCopyVram(&cafe_tiles, DOOR_TILES, &cafe_tiles_end - &cafe_tiles);
    dmaCopyVram(&cafe_cup, 0x2d00, 64);
    cafeMap(&cafe_map);
    clearMenuText();
    clearDialogue();
    line(21, "");
    phase = CAFE;
    cafeStage = BUY_COFFEE;
    cafeX = 85;
    cafeY = 168;
    cafeFacingLeft = 1;
    cafeWalking = 0;
    question = answer = mistakes = 0;
    cafePoints=15000;
    oamSetEx(0, OBJ_LARGE, OBJ_SHOW);
    oamSetEx(8, OBJ_SMALL, OBJ_SHOW);
    card("BOTH WAYS / THE COFFEE SHOP", "UP-LEFT TO THE COUNTER. $3.", "D-PAD: WALK    A: BUY COFFEE");
}

static s16 distance(s16 a, s16 b);
enum { ESPRESSO_MAP=0x5000 };
static u8 brewStep, brewRest;
static s16 brewX, brewSpeed;

static void beginBrew(void)
{
    setScreenOff();
    oamSetVisible(0,OBJ_HIDE);
    oamSetEx(8,OBJ_SMALL,OBJ_SHOW);
    dmaCopyVram(&espresso_tiles,DOOR_TILES,&espresso_tiles_end-&espresso_tiles);
    dmaCopyVram(&espresso_maps,ESPRESSO_MAP,8192);
    bgSetMapPtr(1,ESPRESSO_MAP,SC_32x32);
    cafeStage=BREW_COFFEE;
    brewStep=brewRest=0;
    brewX=40;
    brewSpeed=2;
    card("SELF SERVICE   /   PAID $3", "1/3  PULL THE SHOT", "TAP A INSIDE THE GOLD BAND");
    spcPlaySound(SFX_TILL);
    setScreenOn();
}

static void updateBrew(u16 pressed)
{
    static const u8 centers[]={88,160,120};
    static const u8 widths[]={18,15,13};
    static const char *steps[]={"1/3  PULL THE SHOT","2/3  STEAM THE MILK","3/3  FINISH WITH FOAM"};
    if (brewRest)
    {
        if (--brewRest) return;
        if (brewStep==3)
        {
            setScreenOff();
            dmaCopyVram(&cafe_tiles,DOOR_TILES,&cafe_tiles_end-&cafe_tiles);
            cafeMap(&cafe_map);
            cafeStage=TAKE_SEAT;
            oamSetEx(0,OBJ_LARGE,OBJ_SHOW);
            oamSetEx(4,OBJ_SMALL,OBJ_SHOW);
            card("BOTH WAYS / THE COFFEE SHOP","PAID $3. ONE COFFEE IN HAND.","DOWN-RIGHT TO CHAIR. A: SIT");
            return;
        }
        line(22,steps[brewStep]);
    }
    if (pressed&KEY_A)
    {
        if (distance(brewX,centers[brewStep])<=widths[brewStep])
        {
            ++brewStep;
            bgSetMapPtr(1,ESPRESSO_MAP+brewStep*1024,SC_32x32);
            if (brewStep==3) spcPlaySound(SFX_PORCELAIN);
            else spcPlaySound(brewStep==2 ? SFX_STEAM : SFX_STEP);
            brewRest=28;
            if (brewStep==3)
            {
                line(22,"THE FOAM LOOKS LIKE A DOOR.");
                line(24,"HE'S ALREADY TAKING NOTES.");
                brewRest=66;
            }
        }
        else
        {
            if (cafePoints>10000) cafePoints-=500;
            line(22,"THAT WAS STEAM. TRY AGAIN.");
            spcPlaySound(SFX_HIT);
            brewRest=35;
        }
        brewSpeed=brewStep==1 ? -2 : brewStep==2 ? 3 : 2;
        brewX=brewSpeed<0 ? 216 : 40;
        return;
    }
    brewX+=brewSpeed;
    if (brewX>=216 || brewX<=40)
    {
        brewX=brewX>=216 ? 216 : 40;
        brewSpeed=-brewSpeed;
    }
}

// A verbal order at the booth becomes a short face-button memory challenge.
static u8 orderRound, orderIndex;
static u16 orderStudy, orderTime;
static void showOrder(void)
{
    static const char *cards[]={"         X    Y    X","       A    B    Y    B","    X    A    X    Y    B"};
    orderIndex=0;
    orderStudy=150+orderRound*30;
    orderTime=300;
    bgSetMapPtr(1,DOOR_OPEN_MAP,SC_32x32);
    card("ONE MORE THING. MY ORDER.",cards[orderRound],"MEMORIZE BUTTONS. WAIT FOR GO!");
    line(4,orderRound==0 ? "TICKET 1/3   DECAF" : orderRound==1 ? "TICKET 2/3   EXTRA HOT" : "TICKET 3/3   JUST WATER");
    line(18,mistakes ? "ONE STRIKE LEFT!" : "TWO STRIKES LEFT");
    spcPlaySound(SFX_TILL);
}

static void updateOrder(u16 pressed)
{
    static const u16 sequence[3][5]={{KEY_X,KEY_Y,KEY_X,0,0},
        {KEY_A,KEY_B,KEY_Y,KEY_B,0},{KEY_X,KEY_A,KEY_X,KEY_Y,KEY_B}};
    u16 key=pressed&(KEY_Y|KEY_A|KEY_X|KEY_B);
    char tally[]="GO!  [.....]    5 SEC";
    u8 i;
    if (orderStudy)
    {
        if (--orderStudy) return;
        line(24,"REPEAT WITH A, B, X, Y");
        spcPlaySound(SFX_PORCELAIN);
    }
    if (!--orderTime || (key && key!=sequence[orderRound][orderIndex]))
    {
        ++mistakes;
        cafePoints-=1500;
        bgSetMapPtr(1,0x3800,SC_32x32);
        spcPlaySound(SFX_HIT);
        line(18,"");
        line(22,orderTime ? "THAT IS NOT WHAT I ORDERED." : "YOU LEFT ME ON HOLD.");
        if (mistakes>=2)
        {
            phase=DOOR_LOSS;
            line(24,"NO CALLBACK. START TO RETRY");
        }
        else
        {
            line(24,"ONE STRIKE. A: READ AGAIN");
            orderTime=0;
        }
        return;
    }
    if (key)
    {
        spcPlaySound(SFX_STEP);
        if (++orderIndex==3+orderRound)
        {
            cafePoints+=orderTime*3;
            if (++orderRound<3) { showOrder();return; }
            clearDialogue();
            line(4,"");
            cafeStage = FIND_DOOR;
            setScreenOff();
            dmaCopyVram(&cafe_tiles,DOOR_TILES,&cafe_tiles_end-&cafe_tiles);
            cafeMap(&cafe_map);
            cafeX = 119;
            cafeY = 158;
            cafeFacingLeft = cafeWalking = 0;
            oamSetEx(8, OBJ_SMALL, OBJ_SHOW);
            oamSetEx(0, OBJ_LARGE, OBJ_SHOW);
            card("BOTH WAYS / YOU GOT THE JOB", "THANK HIM AND SEE YOURSELF OUT", "UP-RIGHT TO THE DOOR. A: PULL");
            return;
        }
    }
    if (key || orderTime%60==59)
    {
        for (i=0;i<5;++i) tally[6+i]=i<orderIndex ? '#' : i<3+orderRound ? '.' : ' ';
        tally[16]='1'+orderTime/60;
        line(22,tally);
    }
}

static void updateCafe(u16 held, u16 pressed)
{
    const struct InterviewQuestion *q;
    if (cafeStage==INTERVIEW && question==QUESTION_COUNT)
    {
        if (orderTime) updateOrder(pressed);
        else if (pressed&KEY_A) showOrder();
        return;
    }
    if (cafeStage == BREW_COFFEE) { updateBrew(pressed); return; }
    if (cafeStage == RESPONSE)
    {
        if (!(pressed & KEY_A)) return;
        clearDialogue();
        if (mistakes >= 2)
        {
            phase = DOOR_LOSS;
            card("BOTH WAYS / NO CALLBACK", "THE JOB WENT TO SOMEONE ELSE.", "START: RESTART AT THE COUNTER");
        }
        else if (correct && ++question == QUESTION_COUNT)
        {
            cafeStage=INTERVIEW;
            orderRound=0;
            showOrder();
        }
        else
        {
            cafeStage = INTERVIEW;
            answer = 0;
            interviewPrompt();
        }
        return;
    }
    if (cafeStage == INTERVIEW)
    {
        if (pressed & (KEY_UP | KEY_DOWN))
        {
            answer = (answer + ((pressed & KEY_DOWN) ? 1 : 2)) % 3;
            interviewPrompt();
        }
        if (!(pressed & KEY_A)) return;
        q = &questions[question];
        correct = answer == q->best;
        if (!correct) { ++mistakes; cafePoints-=1500; }
        spcPlaySound(correct ? SFX_STEP : SFX_HIT);
        cafeStage = RESPONSE;
        bgSetMapPtr(1,correct ? 0x5c00 : 0x3800,SC_32x32);
        clearDialogue();
        line(26, "");
        if (correct)
            card("THE INTERVIEWER", q->reply, "A: CONTINUE");
        else
            card("THE INTERVIEWER", q->hint, mistakes == 1 ? "ONE STRIKE. A: TRY AGAIN" : "SECOND STRIKE. A: CONTINUE");
        line(4, "");
        return;
    }

    walkCafe(held);
    if (!(pressed & KEY_A)) return;
    if (cafeStage == BUY_COFFEE && cafeX >= 20 && cafeX <= 66 && cafeY <= 147)
    {
        beginBrew();
    }
    else if (cafeStage == TAKE_SEAT && cafeX >= 104 && cafeX <= 135 && cafeY >= 153 && cafeY <= 166)
    {
        cafeStage = INTERVIEW;
        oamSetVisible(0, OBJ_HIDE);
        oamSetVisible(4, OBJ_HIDE);
        oamSetVisible(8, OBJ_HIDE);
        setScreenOff();
        dmaCopyVram(&booth_tiles,DOOR_TILES,&booth_tiles_end-&booth_tiles);
        dmaCopyVram(&booth_pass,0x5c00,2048);
        dmaCopyVram(&booth_fail,0x3800,2048);
        cafeMap(&cafe_seated);
        interviewPrompt();
    }
    else if (cafeStage == FIND_DOOR && cafeX >= 208 && cafeY <= 135)
    {
        oamSetVisible(0, OBJ_HIDE);
        oamSetVisible(8, OBJ_HIDE);
        beginDoor();
    }
}

static void resetPlayer(s16 x)
{
    playerX = x;
    height = 0;
    velocity = 0;
    facingLeft = 0;
}

static u8 caughtCrew, turboReturn, turboReady;
static u16 turboPoints, turboTimer;
static u8 derby, startClock;
static s16 rivals[2];
static u16 raceTick;
static void drawRaceMap(s16 position)
{
    char map[] = ".......................| WC";
    u8 team = (crewLead - 16) >> 7;
    u8 you = (position - 16) >> 7;
    map[team] = 'T';
    map[you] = team == you ? '*' : 'Y';
    line(4, map);
}

static void beginTurbo(void)
{
    bgSetGfxPtr(1, ROOM_TILES);
    bgSetMapPtr(1, OFFICE_MAP, SC_32x32);
    setScreenOff();
    dmaCopyCGram(&turbo_palette, 128, 32);
    dmaCopyVram(&run_extra,0x3800,4096);
    dmaCopyVram(&signal_tiles, 0x2d00, 96);
    setScreenOn();
    phase = TURBO_BRIEF;
    turboReturn=0;
    derby=0;
    turboPoints=17000;
    clearMenuText();
    line(4, "Y = YOU    T = TURBO TEAM");
    line(19,"BONUS FOR A FAST RETURN TRIP");
    card("LEVEL 1 / TURBO TIME TRYOUT", "CATCH THEM BEFORE THE BATHROOM",
         "D-PAD RUN  B VAULT  START: GO");
}

static void updateJump(u16 pressed, s16 surface, s16 launchSpeed)
{
    if ((pressed & KEY_B) && height == surface)
    {
        velocity = launchSpeed;
        spcPlaySound(SFX_JUMP);
    }
    if (height != surface || velocity)
    {
        height += velocity;
        velocity -= 5;
        if (height <= surface)
        {
            height = surface;
            velocity = 0;
        }
    }

}

static void drawRace(u16 pose);

static void enterWing(u8 next)
{
    const struct Wing *w;
    if (!next && turboReturn) next=5;
    courseIndex=derby ? next+WING_COUNT : next;
    w=&wings[courseIndex];
    WaitForVBlank();
    setScreenOff();
    wing = next;
    if (derby) dmaCopyCGram(&cup_colors+((u16)next<<5),64,32);
    gloveNeeded = next == 3 || next == 4;
    dmaCopyVram(w->tiles, DOOR_TILES, w->end - w->tiles);
    dmaCopyVram(w->map, COURSE_MAP, 4096);
    bgSetGfxPtr(1, DOOR_TILES);
    bgSetMapPtr(1, COURSE_MAP, SC_64x32);
    bgSetScroll(1, 0, 0);
    if (!next)
    {
        resetPlayer(16);
        playerY = 142;
        crewLead = 52;
        caughtCrew = 0;
        signal = FREE_RUN;
        signalTimer = w->green;
    }
    playerX = 16;
    camera = 0;
    phase = RACE;
    oamSetEx(0, OBJ_LARGE, OBJ_SHOW);
    oamSetEx(4, OBJ_LARGE, OBJ_SHOW);
    oamSetEx(8, OBJ_LARGE, OBJ_SHOW);
    oamSetEx(12, OBJ_SMALL, OBJ_SHOW);
    line(2, w->name);
    if (!next)
        line(22, "GREEN! D-PAD TO RUN.");
    line(24, caughtCrew ? "WITH THE TEAM! TO THE BATHROOM" : "CATCH THE TEAM!       B: VAULT");
    oamSetEx(28, OBJ_LARGE, OBJ_HIDE);
    if (gloveNeeded)
        line(24, wing == 3 ? "GET GLOVE ON FLOOR: BACK LANE" : "GET GLOVE ON FLOOR: FRONT LANE");
    if (derby)
    {
        gloveNeeded=0;
        if (!next)
        {
            rivals[0]=rivals[1]=16;
            startClock=90;
            raceTick=0;
            line(4,"TURBO CUP   /   ON YOUR MARKS");
            line(22,"3");
            spcPlaySound(SFX_WHISTLE);
        }
        line(24,"DODGE BINS   B: JUMP STRIPES");
    }
    else if (turboReturn)
    {
        // The crew wants its gloves back. This time it's a flat-out chase.
        resetPlayer(FINISH_X);
        facingLeft=1;
        playerY=128;
        signal=FREE_RUN;
        camera=256;
        bgSetScroll(1,camera,0);
        if (next==5)
        {
            turboTimer=1080;
            turboReady=0;
            crewLead=BATHROOM_X+72;
            line(4,"GET OUT IN 18 SECONDS");
            line(22,"HOLD LEFT TO START THE CLOCK");
        }
        line(2,next==5 ? "1/3  THEY DROPPED THE GLOVES!" :
             next==4 ? "2/3  BASEMENT / FRONT GLOVE" : "3/3  LAUNDRY / BACK GLOVE");
        line(24,next==5 ? "RUN LEFT!  B: VAULT  NO STOPS" :
             next==4 ? "GRAB GLOVE: DOWN. RUN LEFT!" : "GRAB GLOVE: UP. EXIT LEFT!");
    }
    else drawRaceMap(next * WING_DISTANCE + playerX);
    drawRace(0);
    setScreenOn();
}

static s16 tableSurface(s16 x, s16 y)
{
    // The full-width table is obstacle 0 in the kitchen, 1 in the sunroom, etc.
    const struct Obstacle *table = &obstacles[courseIndex][wing % 4];
    u8 i;
    if (derby)
    {
        for (i=0;i<4;++i)
        {
            table=&obstacles[courseIndex][i];
            if (table->back==TRACK_BACK && table->front==TRACK_FRONT &&
                x>=table->left-3 && x<=table->right+3)
                return table->clearance*16;
        }
        return 0;
    }
    if (x >= table->left - 3 && x <= table->right + 3 &&
        y >= table->back && y <= table->front)
        return table->clearance * 16;
    return 0;
}

static u8 blocked(s16 x, s16 y, s16 altitude)
{
    u8 i;
    const struct Obstacle *obstacle;
    for (i = 0; i < 4; ++i)
    {
        obstacle = &obstacles[courseIndex][i];
        if (x >= obstacle->left - 3 && x <= obstacle->right + 3 &&
            y >= obstacle->back && y <= obstacle->front &&
            altitude < obstacle->clearance * 16)
            return 1;
    }
    return 0;
}

static void updateCamera(void)
{
    camera = playerX - 92;
    if (camera < 0)
        camera = 0;
    if (camera > 256)
        camera = 256;
}

static void changeScene(u8 next, u16 map)
{
    u16 slot;
    for (slot=40;slot<=56;slot+=4) oamSetVisible(slot,OBJ_HIDE);
    phase = next;
    bgSetGfxPtr(1, ROOM_TILES);
    bgSetMapPtr(1, map, SC_32x32);
    bgSetScroll(1, 0, 0);
}

static s16 distance(s16 a, s16 b)
{
    return a > b ? a - b : b - a;
}

static void changeSignal(void)
{
    const struct Wing *w = &wings[wing];
    if (signal == FREE_RUN)
    {
        signal = WARNING;
        signalTimer = w->warning;
        line(22, "GET READY! RELEASE D-PAD.");
        spcPlaySound(SFX_WHISTLE);
    }
    else if (signal == WARNING)
    {
        signal = INSPECTION;
        signalTimer = w->red;
        line(22, "HANDS UP! STAY STILL ON FLOOR.");
        spcPlaySound(SFX_BRAKE);
    }
    else
    {
        signal = FREE_RUN;
        signalTimer = w->green;
        line(22, "GREEN! D-PAD TO RUN.");
        spcPlaySound(SFX_SPRINT);
    }
}

static void backToArtBooks(const char *reason)
{
    changeScene(ART_BOOKS, BEDROOM_MAP);
    line(4, "");
    spcPlaySound(SFX_HIT);
    card("MITCH BRYANT / DRAMATIZATION", reason, "PRESS START TO TRY AGAIN");
}

static void returnRace(void)
{
    s16 position=wing*WING_DISTANCE+playerX;
    if (!(turboTimer&1)) crewLead-=2;
    else --crewLead;
    if (crewLead>position+90) crewLead=position+90;
    if (--turboTimer==0 || crewLead<=position+10)
    {
        if (turboPoints>5000) turboPoints-=1000;
        backToArtBooks(turboTimer ? "THEY TOOK THE GLOVES BACK!" : "YOU MISSED THE GETAWAY!");
        return;
    }
    if (turboTimer%30==29)
    {
        char row[]="TIME 18   LEAD 000   << LEFT";
        u8 left=turboTimer/60+1;
        u8 lead=crewLead-position;
        row[5]='0'+left/10;
        row[6]='0'+left%10;
        row[15]+=lead/100;
        row[16]+=lead/10%10;
        row[17]+=lead%10;
        line(4,row);
    }
    if (gloveNeeded)
    {
        s16 gx=wing==3 ? 264 : 364;
        if (!height && distance(playerX,gx)<=14 && distance(playerY,wing==3 ? 124 : 160)<=10)
        {
            gloveNeeded=0;
            line(24,wing==3 ? "BOTH SAFE! EXIT LEFT!" : "ONE SAFE! RUN LEFT!");
            spcPlaySound(SFX_GLOVE);
        }
        else if (playerX<gx && gloveNeeded) playerX=gx;
    }
    if (playerX==16)
    {
        if (wing>3) enterWing(wing-1);
        else
        {
            turboPoints+=turboTimer*8;
            line(4,"");
            turboReturn=0;
            derby=1;
            changeScene(TURBO_BRIEF,OFFICE_MAP);
            spcPlaySound(SFX_GLOVE);
            card("YOU JOINED THE TURBO TEAM!","BEAT BOTH TO THE PORTA-POTTY!","START: TURBO CUP   B: VAULT");
        }
        return;
    }
    camera=playerX-132;
    if (camera<0) camera=0;
    if (camera>256) camera=256;
}

// Two staggered surges per cycle. Both racers keep their lead across rooms.
static void updateCup(void)
{
    s16 position=wing*WING_DISTANCE+playerX;
    s16 fastest;
    u8 i,rank=1;
    ++raceTick;
    for (i=0;i<2;++i)
    {
        u8 beat=(raceTick+i*64)&127;
        rivals[i]+=2+(raceTick&1);
        if (beat<32)
        {
            if (!(beat&3)) ++rivals[i];
        }
        else if ((beat-32)%7==0) --rivals[i];
        if (rivals[i]>position) ++rank;
    }
    fastest=rivals[0]>rivals[1] ? rivals[0] : rivals[1];
    if (fastest>=BATHROOM_X)
    {
        backToArtBooks("THEY GOT THE LAST STALL!");
        return;
    }
    if (position>=BATHROOM_X)
    {
        turboPoints+=(BATHROOM_X-fastest)*20;
        line(4,"");
        markClear();
        changeScene(RESULTS,OFFICE_MAP);
        card("TURBO CUP / FIRST PLACE","THAT WAS A TURBO TIME!",replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
        return;
    }
    if (!(raceTick&7))
    {
        line(4,rank==1 ? "TURBO CUP    1ST   HOLD IT!" :
               rank==2 ? "TURBO CUP    2ND   PASS ONE!" : "TURBO CUP    3RD   PASS BOTH!");
    }
    if (raceTick==60) line(22,"FIRST TO THE PORTA-POTTY WINS");
    if (playerX==FINISH_X) enterWing(wing+1);
    else updateCamera();
}

static void updateRace(u16 held, u16 pressed)
{
    s16 oldX = playerX, nextX = playerX, nextY = playerY;
    s16 position, oldLead = crewLead;
    s16 step=derby ? 2+((raceTick+1)&1) : 2;
    u16 direction = held & (KEY_LEFT | KEY_RIGHT | KEY_UP | KEY_DOWN);
    if (derby)
    {
        if (startClock)
        {
            --startClock;
            if (startClock==60 || startClock==30)
            {
                line(22,startClock==60 ? "2" : "1");
                spcPlaySound(SFX_WHISTLE);
            }
            if (!startClock)
            {
                line(22,"GO! GO! GO!");
                spcPlaySound(SFX_SPRINT);
            }
            return;
        }
    }
    else if (turboReturn)
    {
        if (!turboReady)
        {
            if (!(held&KEY_LEFT)) return;
            turboReady=1;
            line(22,"KEEP RUNNING! BEAT THE TEAM!");
            spcPlaySound(SFX_SPRINT);
        }
    }
    else
    {
        if (!signalTimer) changeSignal();
        --signalTimer;
    }
    updateJump(pressed, tableSurface(playerX, playerY), 100);
    if (held & KEY_LEFT)
        nextX -= step;
    else if (held & KEY_RIGHT)
        nextX += step;
    if (held & KEY_UP)
        nextY -= step;
    else if (held & KEY_DOWN)
        nextY += step;

    if (nextY >= TRACK_BACK && nextY <= TRACK_FRONT &&
        !blocked(playerX, nextY, height))
        playerY = nextY;
    if (nextX >= 16 && nextX <= FINISH_X &&
        !blocked(nextX, playerY, height))
        playerX = nextX;
    else if (nextX > FINISH_X)
        playerX = FINISH_X;
    if (held & (KEY_LEFT | KEY_RIGHT))
        facingLeft = (held & KEY_LEFT) != 0;

    if (derby) { updateCup();return; }
    if (turboReturn) { returnRace();return; }
    if (signal == INSPECTION)
    {
        if (height && height == tableSurface(playerX, playerY))
        {
            backToArtBooks("CAUGHT STANDING ON THE TABLE!");
            return;
        }
        if (height > 0)
        {
            backToArtBooks("CAUGHT JUMPING. ART BOOK TIME.");
            return;
        }
        if (direction)
        {
            backToArtBooks("CAUGHT RUNNING. ART BOOK TIME.");
            return;
        }
    }
    position = wing * WING_DISTANCE + playerX;
    if (signal == FREE_RUN && crewLead < BATHROOM_X)
    {
        if (!caughtCrew)
            crewLead += 1 + ((frame & 3) == 0);
        else if (crewLead < position + 42)
            crewLead += 2;
        if (crewLead > BATHROOM_X) crewLead = BATHROOM_X;
    }
    if (!caughtCrew && signal == FREE_RUN && (held & KEY_RIGHT) &&
        (playerX > oldX || position == BATHROOM_X) &&
        position + 12 >= oldLead)
    {
        caughtCrew = 1;
        spcPlaySound(SFX_WIN);
        line(24, "WITH THE TEAM! TO THE BATHROOM");
    }
    if (!caughtCrew && crewLead >= BATHROOM_X)
    {
        backToArtBooks("THEY GOT TO THE BATHROOM FIRST");
        return;
    }
    if ((frame & 15) == 0)
        drawRaceMap(position);
    if (gloveNeeded)
    {
        s16 gx=wing==3 ? 264 : 364;
        s16 gy=wing==3 ? 124 : 160;
        if (!height && distance(playerX,gx)<=14 && distance(playerY,gy)<=10)
        {
            gloveNeeded=0;
            line(24,wing==3 ? "LEFT GLOVE! FIND ITS MATCH." : "BOTH GLOVES! TURBO CERTIFIED.");
            spcPlaySound(SFX_GLOVE);
        }
        else if (playerX>gx+14)
        {
            playerX=gx+14;
            if (gloveNeeded==1)
            {
                gloveNeeded=2;
                line(24,wing==3 ? "MOVE UP TO GRAB THE GLOVE!" : "MOVE DOWN TO GRAB THE GLOVE!");
                spcPlaySound(SFX_MENU);
            }
        }
    }
    if (playerX == FINISH_X)
    {
        if (wing + 1 < WING_COUNT)
            enterWing(wing + 1);
        else if (caughtCrew)
        {
            turboReturn=1;
            enterWing(5);
        }
        return;
    }
    updateCamera();
}

enum {
    MUD_TILE = CHARACTER_TILE_STRIDE, MUD_ROLL = 128, RECEIPT_TILE = 194, MUD_TOP = 2,
    MUD_LAST_ROOM = 4, MUD_MAX_PIES = 5, MUD_RECEIPT_OAM = 24, WIFE_OAM = 36, WIFE_TILE = MUD_TILE + 4
};
static const u8 mudFloorY[] = {148, 108, 68};
#include "mud_ladders.h"

struct PieRoute { u8 start, floor; s8 direction; u8 fast; };
static const struct PieRoute pieRoutes[][MUD_MAX_PIES] = {
    {{222, 0, -1, 0}, {30, 1, 1, 0}, {227, 2, -1, 0}},
    {{45, 0, 1, 1}, {228, 1, -1, 0}, {27, 2, 1, 0}, {130, 0, 1, 1}},
    {{220, 0, -1, 0}, {53, 1, 1, 1}, {190, 2, -1, 0}, {78, 2, -1, 0}},
    {{216, 0, -1, 1}, {33, 1, 1, 1}, {226, 2, -1, 0},
     {150, 0, -1, 1}, {160, 2, -1, 0}},
    {{224, 0, -1, 1}, {25, 1, 1, 0}, {135, 1, 1, 0},
     {55, 2, 1, 0}, {168, 2, 1, 0}}
};
static const u8 pieCounts[] = {3, 4, 4, 5, 5};
static const u8 mudStarts[] = {90, 164, 102, 109, 149};
static u8 mudRoom, mudFloor, mudClimbing, mudReceipt, mudGrace, mudTick, mealFrame;
static u8 carryingReceipt, roomDelivered, mudWaiting;
static const u8 wifeX[] = {226, 32, 226, 226, 32};
enum { BITE_FRAMES = 28 };
static s16 mudY, mudX[MUD_MAX_PIES];

// Keep every previous best attainable without the old timed finish.
enum { MUD_MAX_SCORE = 17500 + 660 * 14 };
static u16 mudPoints;

static void beginMudRoom(u8 room)
{
    u8 i;
    u8 *map = &mud_room_one;
    if (phase==MENU) mudPoints=MUD_MAX_SCORE;
    if (room == 1)
        map = &mud_room_two;
    else if (room == 2)
        map = &mud_room_three;
    else if (room == 3)
        map = &mud_room_four;
    else if (room == MUD_LAST_ROOM)
        map = &mud_room_five;
    setScreenOff();
    if (phase == MENU)
    {

        dmaCopyVram(&mud_runner, 0x2000, &mud_runner_end - &mud_runner);
        dmaCopyCGram(&mud_palette, 176, 32);
        dmaCopyCGram(&wife_palette, 192, 32);
    }
    switch (room)
    {
    case 0: dmaCopyVram(&mud_deck0, DOOR_TILES, &mud_deck0_end - &mud_deck0); break;
    case 1: dmaCopyVram(&mud_deck1, DOOR_TILES, &mud_deck1_end - &mud_deck1); break;
    case 2: dmaCopyVram(&mud_deck2, DOOR_TILES, &mud_deck2_end - &mud_deck2); break;
    case 3: dmaCopyVram(&mud_deck3, DOOR_TILES, &mud_deck3_end - &mud_deck3); break;
    case 4: dmaCopyVram(&mud_deck4, DOOR_TILES, &mud_deck4_end - &mud_deck4); break;
    }
    dmaCopyVram(map, DOOR_OPEN_MAP, 2048);
    bgSetGfxPtr(1, DOOR_TILES);
    bgSetMapPtr(1, DOOR_OPEN_MAP, SC_32x32);
    bgSetScroll(1, 0, 0);
    setScreenOn();

    clearMenuText();
    resetPlayer(mudStarts[room]);
    oamSetEx(0, OBJ_LARGE, OBJ_SHOW);
    phase = MUD_PLAY;
    mudRoom = room;
    mudFloor = 0;
    mudClimbing = 0;
    mudReceipt = carryingReceipt = roomDelivered = 0;
    mealFrame = BITE_FRAMES;
    mudWaiting = 1;
    mudGrace = 0;
    mudTick = 0;
    mudY = mudFloorY[0];
    for (i = 0; i < MUD_MAX_PIES; ++i)
    {
        mudX[i] = pieRoutes[room][i].start;
        oamSetEx(4 + i * 4, OBJ_LARGE, OBJ_HIDE);
    }
    oamSetEx(MUD_RECEIPT_OAM, OBJ_SMALL, OBJ_HIDE);
    oamSetEx(WIFE_OAM, OBJ_LARGE, OBJ_SHOW);
    card(room == 0 ? "MUDPIES / 1 OF 5" : room == 1 ? "MUDPIES / 2 OF 5" :
         room == 2 ? "MUDPIES / 3 OF 5" : room == 3 ? "MUDPIES / 4 OF 5" :
         "5/5  THE LAST SQUARE",
         room == MUD_LAST_ROOM ? "EACH BITE REVERSES THE PIES!" : "TAKE ONE RECEIPT TO YOUR WIFE.",
         "D-PAD: MOVE/CLIMB   B: JUMP");
    line(4, "DELIVERED 0/3   MOVE TO BEGIN");
}

static u8 updatePies(void)
{
    u8 i;
    const struct PieRoute *pie;
    s8 flow = mudRoom == MUD_LAST_ROOM && roomDelivered == 1 ? -1 : 1;
    ++mudTick;
    for (i = 0; i < pieCounts[mudRoom]; ++i)
    {
        pie = &pieRoutes[mudRoom][i];
        mudX[i] += flow * pie->direction * (pie->fast && (mudTick & 1) ? 2 : 1);
        if (mudX[i] > 237)
            mudX[i] = 17;
        else if (mudX[i] < 17)
            mudX[i] = 237;
        if (pie->floor == mudFloor && !mudClimbing && !mudGrace &&
            height < 15 * 16 && distance(playerX, mudX[i]) < 8)
            return 1;
    }
    return 0;
}

static void updateMud(u16 held, u16 pressed)
{
    if (phase != MUD_PLAY)
    {

        if (pressed & KEY_START)
        {
            beginMudRoom(mudRoom);
        }
        return;
    }

    if (mealFrame < BITE_FRAMES)
    {
        ++mealFrame;
        if (mealFrame == 13 && mudRoom == MUD_LAST_ROOM && roomDelivered < 3)
        {
            line(22, "FLUSH! PIES CHANGE DIRECTION.");
            spcPlaySound(SFX_FLUSH);
        }
        if (mealFrame == BITE_FRAMES)
        {
            if (roomDelivered == 3)
            {
                if (mudRoom < MUD_LAST_ROOM)
                    beginMudRoom(mudRoom + 1);
                else
                {
                    phase=MUD_WIN;
                    markClear();
                    line(22,"SHE ATE ALL 15 GIFT RECEIPTS.");
                    line(24,replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
                }
            }
            else
            {
                mudGrace = 24;
                line(22, mudRoom == MUD_LAST_ROOM ? "FLUSH! PIES NOW REVERSED." : "BACK FOR ANOTHER RECEIPT!");
                if (mudRoom == MUD_LAST_ROOM) spcPlaySound(SFX_HIT);
                line(24, "D-PAD: MOVE/CLIMB   B: JUMP");
            }
        }
        return;
    }
    // Let the player survey each board, including on a Start retry.
    // Only an actual step or jump starts the opening protection timer.
    if (mudWaiting)
    {
        if (!(held & (KEY_LEFT | KEY_RIGHT)) && !(pressed & KEY_B)) return;
        mudWaiting = 0;
        mudGrace = snes_fps;
        line(4, "DELIVERED 0/3   SAFE [===]");
    }
    else if (mudGrace)
    {
        --mudGrace;
        if (!roomDelivered && !mudFloor)
        {
            if (mudGrace == 36) line(4, "DELIVERED 0/3   SAFE [== ]");
            if (mudGrace == 18) line(4, "DELIVERED 0/3   SAFE [=  ]");
            if (!mudGrace) line(4, "DELIVERED 0/3");
        }
    }
    if (mudClimbing)
    {
        // The rung number identifies the lower floor of the ladder, plus one.
        u8 lower = mudClimbing - 1;
        if (held & KEY_UP) --mudY;
        else if (held & KEY_DOWN) ++mudY;
        if (mudY <= mudFloorY[lower + 1] || mudY >= mudFloorY[lower])
        {
            mudFloor = mudY <= mudFloorY[lower + 1] ? lower + 1 : lower;
            mudClimbing = 0;
            mudGrace = 12;
        }
    }
    else if (mudFloor < MUD_TOP && !height && (held & KEY_UP) &&
             distance(playerX, mudLadders[mudRoom][mudFloor]) <= 9)
    {
        playerX = mudLadders[mudRoom][mudFloor];
        mudClimbing = mudFloor + 1;
        --mudY;
    }
    else if (mudFloor && !height && (held & KEY_DOWN) &&
             distance(playerX, mudLadders[mudRoom][mudFloor - 1]) <= 9)
    {
        playerX = mudLadders[mudRoom][mudFloor - 1];
        mudClimbing = mudFloor;
        ++mudY;
    }
    else
    {
        updateJump(pressed, 0, 68);
        if ((held & KEY_LEFT) && playerX > 18)
        {
            playerX -= 2;
            facingLeft = 1;
        }
        if ((held & KEY_RIGHT) && playerX < 237)
        {
            playerX += 2;
            facingLeft = 0;
        }
    }

    if (updatePies())
    {
        phase = MUD_LOSS;
        if (mudPoints>5000) mudPoints-=500;
        spcPlaySound(SFX_SPLAT);
        line(22, "YOU GOT MUDPIED.");
        line(24, "START RETRY     SELECT MENU");
        return;
    }
    if (!mudClimbing && !carryingReceipt && !(mudReceipt & (1 << mudFloor)) &&
        distance(playerX, giftCenters[mudRoom][mudFloor]) <= 13 && height <= 34 * 16)
    {
        mudReceipt |= 1 << mudFloor;
        carryingReceipt = mudFloor + 1;
        line(22, wifeX[mudRoom] < 128 ? "TO YOUR WIFE: TOP LEFT" : "TO YOUR WIFE: TOP RIGHT");
        line(24, "A: HAND HER THE RECEIPT");
        spcPlaySound(SFX_RECEIPT);
    }
    if (carryingReceipt && !mudClimbing && mudFloor == MUD_TOP && !height &&
        distance(playerX, wifeX[mudRoom]) <= 20 && (pressed & KEY_A))
    {
        char tally[] = "DELIVERED 0/3";
        carryingReceipt = 0;
        tally[10] += ++roomDelivered;
        line(4, tally);
        line(22, "SHE EATS THE RECEIPT.");
        line(24, "");
        spcPlaySound(SFX_GULP);
        mealFrame = 0;
    }
}

static void drawMud(u16 held)
{
    u8 i;
    u8 pose = 0;
    if (phase == MUD_WIN)
        pose = POSE_TILE;
    else if (height)
        pose = VAULT_TILE;
    else if (held & (KEY_LEFT | KEY_RIGHT | KEY_UP))
        pose = ((frame >> 3) & 1) * STRIDE_TILE;
    oamSet(0, playerX - CHARACTER_WIDTH / 2, mudY - CHARACTER_HEIGHT - (height >> 4),
           3, facingLeft, 0, pose, 0);
    for (i = 0; i < pieCounts[mudRoom]; ++i)
    {
        const struct PieRoute *route=&pieRoutes[mudRoom][i];
        oamSet(4 + i * 4, mudX[i] - 8, mudFloorY[route->floor] - 16,
               3, (route->direction < 0) ^ (mudRoom == MUD_LAST_ROOM && roomDelivered == 1),
               0, MUD_ROLL + ((mudTick + i*5) & 12), 3);
    }
    for (i = 0; i <= MUD_TOP; ++i)
    {
        if (carryingReceipt == i + 1)
            oamSet(MUD_RECEIPT_OAM + i * 4, playerX + (facingLeft ? -11 : 4),
                   mudY - 14 - (height >> 4), 3, 0, 0, RECEIPT_TILE, 3);
        else if (mudReceipt & (1 << i))
            oamSetVisible(MUD_RECEIPT_OAM + i * 4, OBJ_HIDE);
        else
            oamSet(MUD_RECEIPT_OAM + i * 4, giftCenters[mudRoom][i] - 4,
                   mudFloorY[i] - 20 - ((frame >> 4) & 1), 3, 0, 0, RECEIPT_TILE, 3);
    }
    {
        u8 wifePose = 0;
        if (mealFrame < BITE_FRAMES) wifePose = mealFrame < 12 ? 1 : 2;
        oamSet(WIFE_OAM, wifeX[mudRoom] - 16, mudFloorY[MUD_TOP] - 31,
               3, wifeX[mudRoom] < 128, 0, WIFE_TILE + wifePose * 4, 4);
    }
}

// The carpet is a single path. Measure runners in pixels along its two
// switchbacks so fans can never catch Jarvis through a seat or velvet rope.
extern u8 escape_ink,escape_people,escape_objs;
enum { CARPET_TURN=464, CARPET_ROW=508, CARPET_END=1480 };
static u16 babyScore, escapeTick, escapeRun;
static s16 babyPath, photoPath, nextCamera;
static u8 babyRound, escapeCrowns, escapeBurst, escapeRest, escapePrompt, escapeMoving;
static u8 escapeTurn, escapeLoss, escapeGap;
static s16 carpetPan;
static const s16 carpetCrowns[]={428,936,1444};
static const u8 cameraRows[]={2,5,7};
static const char *const escapeRooms[]={"1/3 STAGE / OUTRUN THE CROWD","2/3 AISLES / WRONG WAY OUT","3/3 LOBBY / NO MORE PICTURES"};

static u8 carpetLeft(s16 t)
{
    return (t>=CARPET_ROW && t<CARPET_ROW*2) ^ (babyRound==1);
}

static s16 carpetX(s16 t)
{
    s16 x;
    if (t<CARPET_TURN) x=24+t;
    else if (t<CARPET_ROW) x=488;
    else if (t<972) x=996-t;
    else if (t<1016) x=24;
    else x=t-992;
    return babyRound==1 ? 512-x : x;
}

static s16 carpetY(s16 t)
{
    if (t<CARPET_TURN) return 164;
    if (t<CARPET_ROW) return 628-t;
    if (t<972) return 120;
    if (t<1016) return 1092-t;
    return 76;
}

static s16 cameraSpot(u8 lane)
{
    s16 wave=((escapeTick>>1)+lane*37)&63;
    return CARPET_ROW*lane+218+(wave<32 ? wave : 63-wave);
}

static void escapeHud(void)
{
    char row[]="0/3  GAP [........]  B READY";
    u8 i;
    row[0]+=escapeCrowns;
    for (i=0;i<escapeGap;++i) row[10+i]='#';
    if (escapeRest) strcpy(row+23,"WAIT");
    line(4,row);
}

static void carpetRoom(void)
{
    static u8 *const tiles[]={&baby_tiles_0,&baby_tiles_1,&baby_tiles_2};
    static u8 *const ends[]={&baby_tiles_0_end,&baby_tiles_1_end,&baby_tiles_2_end};
    static u8 *const maps[]={&baby_map_0,&baby_map_1,&baby_map_2};
    u8 i;
    setScreenOff();
    dmaCopyVram(tiles[babyRound],DOOR_TILES,ends[babyRound]-tiles[babyRound]);
    dmaCopyVram(maps[babyRound],ROOM_MAP,4096);
    dmaCopyCGram(&escape_ink+((u16)babyRound<<5),64,32);
    bgSetGfxPtr(1,DOOR_TILES);
    bgSetMapPtr(1,ROOM_MAP,SC_64x32);
    carpetPan=babyRound==1 ? 256 : 0;
    bgSetScroll(1,carpetPan,0);
    for (i=0;i<=52;i+=4) oamSetEx(i,OBJ_LARGE,OBJ_HIDE);
    escapeTick=babyPath=0;
    photoPath=-128;
    escapeGap=8;
    nextCamera=999;
    escapeCrowns=escapeBurst=escapeRest=escapePrompt=escapeMoving=escapeTurn=0;
    card(escapeRooms[babyRound],"FOLLOW THE CARPET. UP AT ENDS.","B ON TEAL ARROWS OR AT CAMERAS");
    escapeHud();
    phase=BABY_ESCAPE;
    spcPlaySound(SFX_BELL);
    setScreenOn();
}

static void beginBabyEscape(void)
{
    setScreenOff();
    dmaCopyCGram(&escape_people,208,96);
    dmaCopyVram(&escape_objs,0x2000,8192);
    clearMenuText();
    babyRound=escapeLoss=0;
    escapeRun=babyScore=0;
    carpetRoom();
    phase=BABY_READY;
    line(22,"JARVIS! THE FANS ARE COMING!");
    line(24,"START RUN / B ON TEAL ARROWS");
}

static void photoFinish(u8 escaped)
{
    escapePrompt=escapeMoving=escapeBurst=0;
    if (escaped)
    {
        phase=BABY_WIN;
        babyScore=30000-escapeRun;
        markClear();
        line(22,"BABY OF THE YEAR HAS LEFT.");
        line(24,replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
    }
    else
    {
        phase=BABY_LOSS;
        if (escapeRun<27000) escapeRun+=1000;
        spcPlaySound(SFX_HIT);
        line(22,escapeLoss ? "THE CROWD CAUGHT UP!" : "ONE MORE PHOTO! GOT YOU!");
        line(24,"START RETRY / B ON TEAL ARROWS");
    }
}

static void updateBaby(u16 held,u16 pressed)
{
    u16 forward,back;
    u8 i,turn,step;
    s16 gap,lanePos;
    if (phase==BABY_READY)
    {
        if (pressed&(KEY_START|KEY_A))
        {
            phase=BABY_ESCAPE;
            line(22,"FOLLOW THE CARPET. UP AT ENDS.");
            line(24,"B ON TEAL ARROWS OR AT CAMERAS");
        }
        return;
    }
    if (phase==BABY_LOSS)
    {
        if (pressed&KEY_START) carpetRoom();
        return;
    }
    if (phase!=BABY_ESCAPE) return;
    ++escapeTick;
    if (escapeRun<28000) ++escapeRun;
    if (escapeRest && !--escapeRest) escapeHud();
    if ((pressed&KEY_B) && !escapeRest)
    {
        // A well-timed dash earns 36 pixels over running. A panic dash
        // earns only 18 and still spends the entire recharge.
        lanePos=babyPath;
        if (lanePos>=1016) lanePos-=1016;
        else if (lanePos>=508) lanePos-=508;
        escapeBurst=(escapePrompt || (lanePos>=40 && lanePos<96) ||
            (lanePos>=352 && lanePos<408) || (lanePos>=184 && lanePos<240 &&
            !(cameraRows[babyRound]&(babyPath<508 ? 1 : babyPath<1016 ? 2 : 4)))) ? 24 : 12;
        escapeRest=64;
        escapeHud();
        spcPlaySound(SFX_PARRY);
    }
    turn=(babyPath>=464 && babyPath<508) || (babyPath>=972 && babyPath<1016);
    if (turn!=escapeTurn)
    {
        escapeTurn=turn;
        line(22,turn ? "UP! TAKE THE NEXT AISLE!" : "KEEP GOING! FOLLOW THE ARROWS.");
    }
    forward=turn ? KEY_UP : carpetLeft(babyPath) ? KEY_LEFT : KEY_RIGHT;
    back=turn ? KEY_DOWN : carpetLeft(babyPath) ? KEY_RIGHT : KEY_LEFT;
    // Alternate one and two pixels per frame for a 50% faster regular pace.
    step=1+(escapeTick&1);
    escapeMoving=1;
    if (escapeBurst) babyPath+=3;
    else if ((held&forward) || (!turn && (held&KEY_UP) &&
             ((babyPath>=448 && babyPath<464) || (babyPath>=956 && babyPath<972))))
        babyPath+=step;
    else if (babyPath && (held&back)) babyPath=babyPath>step ? babyPath-step : 0;
    else escapeMoving=0;
    if (escapeCrowns<3 && babyPath>=carpetCrowns[escapeCrowns])
    {
        ++escapeCrowns;
        spcPlaySound(SFX_VOTE);
        escapeHud();
        if (escapeCrowns==3) line(22,"THREE CROWNS! GO TO THE EXIT!");
    }
    if (babyPath>=CARPET_END)
    {
        babyPath=CARPET_END;
        if (babyRound==2) photoFinish(1);
        else { ++babyRound; carpetRoom(); }
        return;
    }
    // Crowd gains per 32 ticks. The lobby gives back one pixel per cycle.
    // Keep the first two rooms on their original 16-tick cadence.
    photoPath+=step;
    if (babyRound==2)
    {
        if (((escapeTick*7)&31)<13) ++photoPath;
    }
    else if (((escapeTick*7)&15)<5+babyRound) ++photoPath;
    gap=babyPath-photoPath-11;
    escapeLoss=gap<=0;
    if (escapeLoss) { escapeGap=0;escapeHud();photoFinish(0);return; }
    i=gap>112 ? 8 : (gap+15)>>4;
    if (i!=escapeGap) { escapeGap=i;escapeHud(); }
    nextCamera=999;
    for (i=0;i<3;++i)
    {
        if (!(cameraRows[babyRound]&(1<<i))) continue;
        gap=cameraSpot(i)-babyPath;
        if (gap>=0 && gap<nextCamera) nextCamera=gap;
        if (!escapeBurst && gap>=-13 && gap<=13)
        {
            photoFinish(0);
            return;
        }
    }
    // Offer two extra pixels of warning in the lobby.
    i=!escapeRest && nextCamera<=(babyRound==2 ? 44 : babyRound ? 45 : 48);
    if (i!=escapePrompt)
    {
        escapePrompt=i;
        line(24,i ? "B NOW! DASH PAST THE CAMERA!" : "B ON TEAL ARROWS OR AT CAMERAS");
        // Keep the cue visual so a quick dash never interrupts a streamed warning.
    }
    if (escapeBurst) --escapeBurst;
}

static void carpetActor(u8 slot,s16 t,u16 tile,u8 pal,u8 flip,s16 lift)
{
    s16 x=carpetX(t)-carpetPan-16;
    if (x<=-32 || x>=256) oamSetVisible(slot,OBJ_HIDE);
    else oamSet(slot,x,carpetY(t)-32-lift,3,flip,0,tile,pal);
}

static void drawBaby(void)
{
    u8 i,walk=(frame>>3)&1;
    u8 hero=phase==BABY_LOSS ? 12 : escapeBurst ? 8 : escapeMoving && walk ? 4 : 0;
    carpetPan=carpetX(babyPath)-128;
    if (carpetPan<0) carpetPan=0;
    if (carpetPan>256) carpetPan=256;
    carpetActor(0,babyPath,hero,5,carpetLeft(babyPath),phase==BABY_WIN ? walk*3 : 0);
    // At the top railing, put the cue beside Jarvis so it clears the HUD.
    if (escapePrompt && babyPath>=1016) carpetActor(4,babyPath-23,128,6,0,1);
    else if (escapePrompt) carpetActor(4,babyPath,128,6,0,20);
    else if (phase==BABY_LOSS) carpetActor(4,babyPath,132,6,0,11);
    else if (phase==BABY_WIN) carpetActor(4,babyPath,76,6,0,20+walk*3);
    else oamSetVisible(4,OBJ_HIDE);
    if (escapeBurst && babyPath>17)
        carpetActor(8,babyPath-17,136,6,carpetLeft(babyPath),0);
    else oamSetVisible(8,OBJ_HIDE);
    for (i=0;i<3;++i)
    {
        u8 slot=12+i*4;
        s16 spot=cameraSpot(i);
        if (cameraRows[babyRound]&(1<<i))
            carpetActor(slot,spot,68+walk*4,6+(i&1),!carpetLeft(spot),0);
        else oamSetVisible(slot,OBJ_HIDE);
        if (escapeCrowns<=i) carpetActor(slot+12,carpetCrowns[i],76,6,0,walk*2-4);
        else oamSetVisible(slot+12,OBJ_HIDE);
        spot=photoPath-i*21;
        if (spot>=0) carpetActor(slot+24,spot,64+((walk+i)&1)*4,7-(i&1),carpetLeft(spot),0);
        else oamSetVisible(slot+24,OBJ_HIDE);
    }
}

enum { GP_LAP = 5100, GP_FINISH = GP_LAP * 4, GP_LEFT = 1, GP_RIGHT = 2 };
static s16 gpX, gpBottleLane, gpCloudX, gpPaulLane;
static u16 gpVentPoint;
static u8 gpPaulWindowsDown, gpRunoff, gpRims;
static u16 gpDistance, gpPaul, gpRoad, gpPaulRoad;
static u8 gpLap, gpBend, gpSpeed, gpFraction, gpPaulFraction, gpTick;
static u8 gpSlow, gpWheel, gpCharge, gpCloud, gpPaulSlow, gpGrid, gpPlace;

// Six pairs circulate at a common road speed. The space between pairs
// exceeds the drawing distance, so only the current pair needs processing.
enum { GP_CARS=2, GP_PACK_LENGTH=850, GP_PACKS=6, GP_SLICKS=4 };
static const s8 packLanes[GP_PACKS][GP_CARS]={
    {-42,6},{8,48},{46,-24},{-8,-48},{-46,34},{39,3}
};
static u8 gpPack;
static s16 gpPackRoad;
static const u16 slickRoad[GP_SLICKS]={960,2370,3460,4470};
static const s8 slickLanes[4][GP_SLICKS]={
    {-39,4,42,-15},{-12,-44,16,38},{-48,25,47,-34},{42,-28,-45,31}
};
static u8 gpSpin, gpContactGrace;
static s8 gpSkidDirection;

static s16 trafficGap(u8 car)
{
    return (car ? 555 : 406)-gpPackRoad;
}

static s16 trafficLane(u8 car)
{
    u8 wave=gpTick+gpPack*19+car*67;
    if (wave>=128) wave=255-wave;
    return packLanes[gpPack][car]+(s16)(wave>>2)-16;
}

enum { GP_CRUISE = 20, GP_BANK_SPEED = 26, GP_BOOST_SPEED = 32 };
static u8 gpBoost, gpDrafting, gpHint;
enum { GP_GAS, GP_FOLLOW_LEFT, GP_FOLLOW_RIGHT, GP_DRAFT, GP_RECOVERY, GP_DEFEND, GP_PICKUP_PASS, GP_SPINNING, GP_RESTARTING, GP_VENT_NOW };

// Race messages are already formatted. Write the default font's tile indices
// straight to its shadow map; the console uploads it at the next VBlank.
static void gpLine(u8 row,const char *text)
{
    u16 *cell=(u16 *)scr_txt_font_map+((u16)row<<5)+1;
    u16 *end=cell+30;
    while (*text && cell<end) *cell++=0x3c00+(*text++-' ');
    while (cell<end) *cell++=0x3c00;
    scr_txt_dirty=1;
}

static void gpDriverHint(u8 hint)
{
    static const char *hints[] = {
        "HOLD B TO ACCELERATE",
        "FOLLOW BLUE ARROWS LEFT + B",
        "FOLLOW BLUE ARROWS RIGHT + B",
        "DRAFT BOOST! KEEP HOLDING B",
        "HOLD B: GET BACK ON THE ROAD",
        "AHEAD! A: VENT WHEN FULL",
        "PAUL IS PULLING OVER. PASS!",
        "SKID! STEERING WILL RETURN",
        "HOLD B TO REGAIN SPEED",
        "PAUL IN YOUR MIRROR! TAP A!"
    };
    if (hint != gpHint) { gpHint=hint; gpLine(24,hints[hint]); }
}

static void gpShowGap(void)
{
    s16 metres = ((s16)gpPaul-(s16)gpDistance)/4;
    char gap[] = "PAUL AHEAD   000 M";
    if (metres < 0 || gpDistance >= gpPaul)
    {
        gap[0]='Y'; gap[1]='O'; gap[2]='U'; gap[3]=' ';
        metres=-metres;
    }
    if (metres>999) metres=999;
    gap[13]=metres>=100 ? '0'+metres/100 : ' ';
    gap[14]=metres>=10 ? '0'+metres/10%10 : ' ';
    gap[15]='0'+metres%10;
    if (gpRunoff)
    {
        char cup[]="PAUL AHEAD   000 M  RIMS 0/3";
        u8 i;
        for (i=0;i<18;++i) cup[i]=gap[i];
        cup[25]+=gpRims;
        gpLine(4,cup);
    }
    else gpLine(4,gap);
}

enum { GP_STOP = GP_LAP+2990, GP_BOARD_TIME = 150 };
static u8 gpBoardClock, gpPassenger;
static u8 gpPickingUp(void)
{
    return !gpPassenger && gpPaul>=GP_STOP-320;
}
static s8 gpCurvature;
static s16 gpDrift;

static s8 gpCurve(u16 road)
{
    return gp_course_curve[((u16)gp_curve_index[road>>5]<<5)+(road&31)];
}

static const s8 *gpScreenCurve;

static void gpRoadScroll(s8 strength)
{
    dmaMemory table;
    table.mem.p=&gp_scroll+((u16)(strength+16)<<7);
    REG_A1T6LH=table.mem.c.addr;
    REG_A1B6=table.mem.c.bank;
    gpCurvature=strength;
    gpScreenCurve=gp_curve_offsets+((u16)(strength+16)<<7);
}

static s16 gpGateLane(u8 second)
{
    static const s8 lanes[] = {-36, 42, 24, -42, -12, 30, 36, -38};
    return lanes[(gpRunoff ? 3-gpLap : gpLap)*2 + second];
}

static void gpStatus(void)
{
    char hud[] = "LAP 1/4    2ND    STINK  ----";
    if (gpRunoff)
    {
        hud[0]='C'; hud[1]='U'; hud[2]='P';
        hud[4]+=gpLap-2; hud[6]='2';
    }
    else hud[4] += gpLap;
    if (gpPlace) { hud[11]='1'; hud[12]='S'; hud[13]='T'; }
    if (gpCharge>=45) hud[25]='=';
    if (gpCharge>=90) hud[26]='=';
    if (gpCharge>=135) hud[27]='=';
    if (gpCharge == 180) { hud[25]='F'; hud[26]='U'; hud[27]='L'; hud[28]='L'; }
    gpLine(2,hud);
}

enum { GP_GRIP_TIME=180, GP_WHEELS=4, GP_FLIGHT_TIME=42 };
static const u16 gpWheelRoad[GP_WHEELS]={280,1470,2720,4220};
static const s8 gpWheelLane[4][GP_WHEELS]={
    {-30,-12,30,35},{-32,34,4,-30},{-36,8,-28,14},{36,36,-22,-30}
};
static u8 gpWheelIndex, gpGrip;
static s8 gpTurnInput, gpLean, gpPaulTurn;
static u8 gpSkyLap, gpPanColumn;

static u8 gpWheelFlight;
static s16 gpWheelLaunchX;
static s8 gpLooseTurn;
static s16 gpProject(s16 lane,u8 depth);

static void gpGripGauge(void)
{
    char timer[]="WHEEL FALLS OFF IN 3";
    if (!gpGrip) { gpLine(26,"WHEEL FELL OFF! GRAB GOLD RIM"); return; }
    timer[19]='1'+(gpGrip-1)/60;
    gpLine(26,timer);
}

static void gpCheckWheel(u16 before)
{
    if (gpWheelFlight) --gpWheelFlight;
    if (gpGrip)
    {
        --gpGrip;
        if (!gpGrip)
        {
            gpWheelLaunchX=gpProject(gpX,55);
            gpWheelFlight=GP_FLIGHT_TIME;
            gpLooseTurn=0;
            spcPlaySound(SFX_CRACK);
        }
        if (!gpGrip || gpGrip==60 || gpGrip==120) gpGripGauge();
    }
    if (gpWheelIndex<GP_WHEELS && before<gpWheelRoad[gpWheelIndex] &&
        gpRoad>=gpWheelRoad[gpWheelIndex])
    {
        if (!gpSpin && distance(gpX,gpWheelLane[gpLap][gpWheelIndex])<=18)
        {
            if (gpRunoff)
            {
                ++gpRims;
                gpShowGap();
                gpBoost=64;
                gpLine(22,gpRims==3 ? "3 RIMS! NOW BEAT PAUL!" : "BONUS RIM! TURBO ENGAGED.");
                spcPlaySound(SFX_REV);
            }
            else if (gpLap==3)
            {
                gpBoost=52;
                gpLine(22,"DELUXE WHEEL! TURBO ENGAGED.");
                spcPlaySound(SFX_REV);
            }
            gpGrip=GP_GRIP_TIME;
            gpLooseTurn=0;
            gpDrift=0;
            gpGripGauge();
            if (gpLap!=3 && !gpRunoff) spcPlaySound(SFX_STEP);
        }
        ++gpWheelIndex;
    }
}

static void beginFocus(void)
{
    u8 i;
    if (phase == MENU)
    {
        setScreenOff();
        gpRunoff=0;
        dmaCopyVram(&gp_panoramas, DOOR_TILES, 5120);
        dmaCopyVram(&focus_tiles, DOOR_TILES+0x0a00, &focus_tiles_end - &focus_tiles);
        dmaCopyVram(&focus_map, 0x5c00, 2048);
        dmaCopyVram(&gp_sprites, 0x2000, 8192);
        // High half of the second OBJ page, above the text glyphs.
        dmaCopyVram(&gp_motion, 0x3800, 4096);
        dmaCopyCGram(&gp_colors, 64, 32);
        dmaCopyCGram(&gp_verge, 96, 32);
        // The broken rim is silver. Gold is reserved for collectible wheels.
        dmaCopyCGram(&gp_colors, 176, 32);
        dmaCopyCGram(&gp_colors+20, 189, 2);
        dmaCopyCGram(&gp_prototype, 192, 32);
        dmaCopyCGram(&gp_prototype, 240, 32);
        // Replace just the window reflections on the charged prototype.
        dmaCopyCGram(&gp_colors+12, 242, 4);
        dmaCopyCGram(&gp_colors+12, 245, 2);
        dmaCopyCGram(&gp_colors, 208, 32);
        dmaCopyCGram(&gp_colors, 224, 32);
        dmaCopyCGram(&traffic_paint, 233, 4);
        bgSetGfxPtr(1, DOOR_TILES);
        bgSetScroll(1,0,0);
        setScreenOn();
    }
    clearMenuText();
    phase = FOCUS_PLAY;
    gpDistance=gpRoad=gpPaulRoad=gpLap=gpBend=gpSpeed=gpTick=0;
    gpFraction=gpPaulFraction=gpSlow=gpCloud=gpPaulSlow=gpWheel=0;
    gpPaul=gpPaulRoad=10;
    gpPlace=gpCharge=0;
    gpX=gpCloudX=gpBottleLane=0;
    gpPaulLane=-45;
    gpVentPoint=0;
    gpPaulWindowsDown=0;
    gpBoardClock=gpPassenger=gpRims=0;
    // The runoff uses the sunset and night legs, with the van gates relocated.
    // Paul still has his passenger and must keep the windows open.
    if (gpRunoff)
    {
        gpLap=2;
        gpDistance=2*GP_LAP;
        gpPaul=gpDistance+10;
        gpPassenger=gpPaulWindowsDown=1;
    }
    gpDrift=0;
    REG_DMAP6=2;
    REG_BBAD6=0x0f; // BG2 horizontal scroll, two writes per band.
    gpRoadScroll(0);
    gpBoost=gpDrafting=gpSpin=gpContactGrace=0;
    gpPackRoad=0; gpPack=gpRunoff ? 3 : 0;
    gpHint=255;
    gpWheelFlight=gpWheelIndex=gpTurnInput=gpLean=gpPaulTurn=gpLooseTurn=0;
    gpGrip=36; // The factory wheel comes off on the opening straight.
    gpSkyLap=gpFinishDepth=255;
    {
        u16 obj;
        for (obj=GP_FINISH_OAM;obj<GP_FINISH_OAM+160;obj+=4)
        {
            oamSetEx(obj,OBJ_SMALL,OBJ_HIDE);
            oamSetXY(obj,0,240);
        }
    }
    gpGrid=gpRunoff ? 135 : 60;
    bgSetMapPtr(1,0x5c00,SC_32x32);
    for (i=0;i<=156;i+=4) oamSetEx(i,i<24 ? OBJ_LARGE : OBJ_SMALL,OBJ_HIDE);
    for (i=160;i<=168;i+=4) oamSetEx(i,OBJ_LARGE,OBJ_HIDE);
    oamSetEx(172,OBJ_LARGE,OBJ_HIDE);
    oamSetEx(176,OBJ_SMALL,OBJ_HIDE);
    oamSetEx(180,OBJ_LARGE,OBJ_HIDE);
    gpGripGauge();
    gpStatus();
    gpShowGap();
    gpLine(22,gpRunoff ? "RUNOFF! 3 RIMS + BEAT PAUL" : "FOLLOW PAUL'S BLUE CAR TO PASS");
    gpLine(24,gpRunoff ? "2 LAPS. GOLD WHEELS BOOST!" : "HOLD B: GAS    A: OPEN WINDOW");
    // Start the scanline transfer before the next frame initializes its table.
    WaitForVBlank();
    REG_HDMAEN=HDMA_CHANNEL6;
}

// Roadside objects and their collision lanes share the same perspective.
static s16 gpProject(s16 lane,u8 depth)
{
    return 128 + gpScreenCurve[depth] + ((lane*(depth+8))>>6);
}

static void gpSprite(u8 slot,s16 x,s16 y,u8 part,u8 large)
{
    u8 tile = (part>>2)*64 + (part&3)*4;
    oamSet(slot,x-(large?16:4),y-(large?32:8),3,0,0,tile,5);
}

static void gpGate(u8 second)
{
    s16 offset = distance(gpX,gpGateLane(second));
    if (offset<=12)
    {
        gpBoost=30;
        gpSpeed=GP_BOOST_SPEED;
        gpSlow=0;
        gpLine(22,"PERFECT FIT! GAP BOOST");
        spcPlaySound(SFX_BOOST);
    }
    else if (offset<60)
    {
        gpSlow=42;
        gpBoost=0;
        gpSpeed=8;
        gpLine(22,"CLIPPED A VAN!");
        spcPlaySound(SFX_HIT);
    }
    else gpLine(22,"OUTSIDE ROUTE. NO GAP BOOST.");
}

static void updateGPHazards(u16 before)
{
    u8 i;
    s16 gap, lane;
    if (gpContactGrace) --gpContactGrace;
    gpPackRoad+=(s16)(gpRoad-before)-1;
    if (gpPackRoad>=GP_PACK_LENGTH)
    {
        gpPackRoad-=GP_PACK_LENGTH;
        if (++gpPack==GP_PACKS) gpPack=0;
    }
    else if (gpPackRoad<0)
    {
        gpPackRoad+=GP_PACK_LENGTH;
        gpPack=gpPack ? gpPack-1 : GP_PACKS-1;
    }
    for (i=0;i<GP_CARS;++i)
    {
        gap=trafficGap(i);
        if (!gpContactGrace && gap>=-10 && gap<=13 && distance(gpX,trafficLane(i))<=19)
        {
            gpBoost=0; gpSpeed=5; gpSlow=50; gpContactGrace=85;
            gpLine(22,"FENDER BENDER! CHANGE LANES.");
            spcPlaySound(SFX_HIT);
        }
    }
    for (i=0;i<GP_SLICKS;++i)
    {
        lane=slickLanes[gpLap][i];
        if (before<slickRoad[i]-310 && gpRoad>=slickRoad[i]-310)
            gpLine(22,lane < -18 ? "OIL ON THE LEFT!" : lane > 18 ? "OIL ON THE RIGHT!" : "OIL DOWN THE MIDDLE!");
        if (before<slickRoad[i] && gpRoad>=slickRoad[i] && distance(gpX,lane)<=19)
        {
            gpSpin=42; gpBoost=0; gpSpeed=4; gpSlow=62; gpContactGrace=80;
            gpSkidDirection=gpX<lane ? -1 : 1;
            gpLine(22,"OIL! SPINNING OUT!");
            spcPlaySound(SFX_SKID);
        }
    }
}

static void updateFocus(u16 held,u16 pressed)
{
    u16 before;
    u8 pace, maxSpeed, bend, inside, place;
    s16 lead, desiredLane;
    s8 strength;
    if (phase != FOCUS_PLAY)
    {
        if (phase==FOCUS_LOSS && (pressed & KEY_START)) beginFocus();
        return;
    }
    if (gpGrid)
    {
        --gpGrid;
        if (gpGrid==30) gpLine(22,"READY...");
        if (!gpGrid) { gpLine(22,"GO!   BEAT PAUL TO THE FLAG."); spcPlaySound(SFX_STEP); }
        return;
    }
    ++gpTick;
    gpTurnInput=((held & KEY_RIGHT)!=0)-((held & KEY_LEFT)!=0);

    if (gpSpin)
    {
        --gpSpin;
        if ((gpSpin&1) && gpSpin>16) gpX+=gpSkidDirection;
    }
    else
    {
        if (gpGrip) gpX+=gpTurnInput*3;
        else
        {
            // Slack at the column delays reversals. The tug alternates predictably.
            s8 demand=gpTurnInput*4;
            s8 tug=0;
            if (gpLooseTurn<demand) ++gpLooseTurn;
            if (gpLooseTurn>demand) --gpLooseTurn;
            if (gpSpeed>=12 && (gpTick&24)!=24) tug=(gpTick&32) ? 1 : -1;
            gpX+=gpLooseTurn/2+tug;
            gpTurnInput=gpLooseTurn ? (gpLooseTurn>0 ? 1 : -1) : tug;
        }
    }
    if (gpLean<gpTurnInput*5) ++gpLean;
    if (gpLean>gpTurnInput*5) --gpLean;
    gpDrift-=gpCurvature*(s16)(gpGrip ? gpSpeed>>1 : gpSpeed);
    if (gpDrift>=384) { ++gpX; gpDrift-=384; }
    else if (gpDrift<=-384) { --gpX; gpDrift+=384; }
    if (gpX < -83) gpX=-83;
    if (gpX > 83) gpX=83;
    inside=(gpBend==GP_LEFT && gpX < -23) || (gpBend==GP_RIGHT && gpX>23);
    lead=(s16)gpDistance-(s16)gpPaul;
    gpDrafting=lead<0 && !gpPickingUp() && distance(gpX,gpPaulLane)<=17 && (held&KEY_B) && !gpSlow;
    if (gpBoost) --gpBoost;
    if (gpDrafting)
    {
        if (!gpBoost) spcPlaySound(SFX_STEP);
        gpBoost=24; // Carry speed through the pass.
    }
    maxSpeed=gpBoost ? GP_BOOST_SPEED : inside ? GP_BANK_SPEED : GP_CRUISE;
    if (gpX < -73 || gpX>73) maxSpeed=9;
    if (gpSlow) { --gpSlow; maxSpeed=9; }
    if (!(held & KEY_B)) maxSpeed=0;
    if (!(gpTick&1))
    {
        if (gpSpeed<maxSpeed) gpSpeed+=2;
        if (gpSpeed>maxSpeed) --gpSpeed;
    }
    if (gpSpin) gpDriverHint(GP_SPINNING);
    else if (gpSlow) gpDriverHint(GP_RESTARTING);
    else if (!(held&KEY_B)) gpDriverHint(GP_GAS);
    else if (lead<0 && gpPickingUp()) gpDriverHint(GP_PICKUP_PASS);
    else if (maxSpeed==9) gpDriverHint(GP_RECOVERY);
    else if (gpDrafting) gpDriverHint(GP_DRAFT);
    else if (lead<0) gpDriverHint(gpX>gpPaulLane ? GP_FOLLOW_LEFT : GP_FOLLOW_RIGHT);
    else if (gpCharge==180 && lead>=14 && lead<=110 && !gpPaulSlow &&
             !gpPickingUp() && distance(gpX,gpPaulLane)<=16) gpDriverHint(GP_VENT_NOW);
    else gpDriverHint(GP_DEFEND);
    if (!(gpTick&15)) gpShowGap();
    if (inside && gpSpeed>=GP_CRUISE+2 && !gpWheel)
    {
        gpWheel=1;
        gpLine(22,"INSIDE LINE! CORNER BOOST");
        spcPlaySound(SFX_BOOST);
    }
    if (gpCharge<180 && gpSpeed && !(gpTick&1))
    {
        ++gpCharge;
        if (gpCharge==45 || gpCharge==90 || gpCharge==135 || gpCharge==180) gpStatus();
    }
    if (gpCloud) --gpCloud;
    if ((pressed&KEY_A) && gpCharge==180)
    {
        gpCharge=0; gpCloud=55; gpCloudX=gpX;
        gpStatus();
        spcPlaySound(SFX_VENT);
        gpVentPoint=gpDistance;
        gpLine(22,"WINDOW OPEN!");
    }
    lead=(s16)gpDistance-(s16)gpPaul;
    // Close enough to draft, Paul tracks the prototype's lane. Further back
    // he sees a fresh cloud in time to steer around it.
    desiredLane=-45;
    if (gpPaulSlow) desiredLane=55;
    else if (lead>0 && lead<=180)
        desiredLane=(gpCloud && lead>115) ? (gpCloudX>0 ? -58 : 58) : gpX;
    if (gpPickingUp()) desiredLane=77;
    gpPaulTurn=(gpPaulLane<desiredLane)-(gpPaulLane>desiredLane);
    gpPaulLane+=gpPaulTurn;
    if (gpCloud && !gpPickingUp() && !gpPaulSlow && gpPaul<=gpVentPoint && gpVentPoint-gpPaul<=20 &&
        distance(gpPaulLane,gpCloudX)<=19)
    {
        gpPaulSlow=100;
        gpPaulWindowsDown=1;
        gpLine(22,"STINKY! HIS WINDOWS ARE DOWN.");
        spcPlaySound(SFX_HIT);
    }
    // With the windows up Paul's sedan has the better top speed. A cloud
    // forces him to air it out for the remainder of this race.
    pace=gpCurve(gpPaulRoad) ? 21 : 26;
    if (gpPaulWindowsDown) pace-=gpRunoff ? 5 : 3;
    if (lead>75) ++pace;
    if (lead>155) pace+=gpPassenger ? 7 : 3;
    if (lead < -240 && pace>GP_CRUISE) pace=GP_CRUISE;
    if ((gpPaulRoad>=1700 && gpPaulRoad<1850) || (gpPaulRoad>=3950 && gpPaulRoad<4100))
        pace=16;
    if (!gpPaulWindowsDown && gpPaul>=GP_FINISH-920) pace=37;
    if (gpPaulSlow) { --gpPaulSlow; pace=11; }
    if (gpPickingUp())
    {
        if (gpPaul>=GP_STOP)
        {
            pace=0;
            if (!gpBoardClock)
            {
                gpBoardClock=GP_BOARD_TIME;
                gpLine(22,"PAUL STOPPED FOR MOTHER-IN-LAW");
                spcPlaySound(SFX_MENU);
            }
            else if (!--gpBoardClock)
            {
                gpPassenger=1;
                gpLine(22,"SHE'S IN! PAUL IS MERGING.");
            }
        }
        else pace=gpPaul>=GP_STOP-100 ? 5 : 10;
    }
    gpPaulFraction+=pace;
    gpPaul+=gpPaulFraction>>2;
    gpPaulRoad+=gpPaulFraction>>2;
    gpPaulFraction&=3;
    if (gpPaulRoad>=GP_LAP) gpPaulRoad-=GP_LAP;

    before=gpRoad;
    gpFraction+=gpSpeed;
    gpDistance+=gpFraction>>2;
    gpRoad+=gpFraction>>2;
    gpFraction&=3;
    if (before<1800 && gpRoad>=1800) gpGate(0);
    if (before<4050 && gpRoad>=4050) gpGate(1);
    if ((before<1480 && gpRoad>=1480) || (before<3730 && gpRoad>=3730))
        gpLine(22,"TOO SMALL? SPLIT THE VANS.");
    if (gpLap==3 && before<4690 && gpRoad>=4690)
    {
        gpBottleLane=gpX;
        gpLine(22,"BOTTLE TEST! HOLD YOUR LINE.");
    }
    if (gpLap==3 && before<4890 && gpRoad>=4890)
    {
        if (distance(gpX,gpBottleLane)<=14)
        {
            if (gpPaulSlow<16) gpPaulSlow=16;
            gpLine(22,"PAUL FLINCHED!");
            spcPlaySound(SFX_STEP);
        }
        else { gpSlow=35; gpLine(22,"YOU FLINCHED."); }
    }

    gpCheckWheel(before);
    updateGPHazards(before);
    if (gpDistance>=GP_FINISH || gpPaul>=GP_FINISH)
    {
        gpPlace=gpDistance>=gpPaul; gpStatus(); gpShowGap();
        if (gpDistance>=GP_FINISH && gpPlace && gpPaulWindowsDown)
        {
            if (!gpRunoff)
            {
                gpRunoff=1;
                beginFocus();
                spcPlaySound(SFX_BOOST);
                return;
            }
            if (gpRims<3)
            {
                phase=FOCUS_LOSS;
                gpLine(22,"RECALLED! NEED 3 GOLD WHEELS.");
                gpLine(24,"START RETRY CUP    SELECT MENU");
                gpLine(26,"");
                spcPlaySound(SFX_HIT);
                return;
            }
            phase=FOCUS_WIN; markClear();
            gpLine(22,"YOU WIN! PAUL'S AWARD:");
            gpLine(24,"BEST PHONE CONNECTION");
            gpLine(26,replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
        }
        else
        {
            phase=FOCUS_LOSS;
            gpLine(26,"");
            if (gpPlace) gpLine(22,"FIRST PLACE. NO STINK HIT!");
            else gpLine(22,gpPaulWindowsDown ? "PAUL WINS IN A SENSIBLE SEDAN." : "HIS WINDOWS STAYED SHUT!");
            gpLine(24,"START RETRY     SELECT MENU");
            spcPlaySound(SFX_HIT);
        }
        return;
    }
    place=gpDistance>=gpPaul;
    if (gpRoad>=GP_LAP)
    {
        gpRoad-=GP_LAP; ++gpLap; gpWheelIndex=0;
        if (gpLap==3)
        {
            gpLine(22,"NIGHT TEST! MIRRORED TURNS.");
            spcPlaySound(SFX_PULL);
        }
        else gpLine(22,gpLap==2 ? "LAP 3. ONE MORE AFTER THIS!" : "LAP TWO!");
        gpPlace=place; gpStatus();
    }
    else if (place!=gpPlace) { gpPlace=place; gpStatus(); }
    strength=gpCurve(gpRoad);
    if (gpLap==3) strength=-strength;
    if (strength!=gpCurvature) gpRoadScroll(strength);
    bend=strength<0 ? GP_LEFT : strength>0 ? GP_RIGHT : 0;
    if (bend!=gpBend) { gpBend=bend; gpWheel=0; }
    if (gpLap==3 && before<100 && gpRoad>=100) gpLine(22,"GOLD RIMS NOW GIVE A BOOST!");
    if (before<340 && gpRoad>=340) gpLine(22,gpLap==3 ? "LONG RIGHT AHEAD  >>" : "LONG LEFT AHEAD  <<");
    if (before<1830 && gpRoad>=1830) gpLine(22,gpLap==3 ? "S-BEND  <<  THEN  >>" : "S-BEND  >>  THEN  <<");
    if (before<2230 && gpRoad>=2230) gpLine(22,gpLap==3 ? "S-BEND SWITCH  >>" : "S-BEND SWITCH  <<");
    if (before<2830 && gpRoad>=2830 && gpLap==1)
        gpLine(22,"MOTHER-IN-LAW PICKUP ON RIGHT");
    if (before<3010 && gpRoad>=3010) gpLine(22,gpLap==3 ? "TIGHT LEFT AHEAD  <<<" : "TIGHT RIGHT AHEAD  >>>");
    if (before<4090 && gpRoad>=4090) gpLine(22,gpLap==3 ? "FINAL RIGHT  >>" : "FINAL LEFT  <<");

}

// Motion tiles start at OBJ 384. Each 32-pixel frame spans four tile columns.
static void gpSedan(u8 slot,s16 x,u8 depth,u8 part,s8 turn,u8 brake,u8 paint)
{
    u16 tile=(part>>2)*64+(part&3)*4;
    if (part==4)
    {
        if (brake) tile=456;
        else if (turn) tile=448;
        else if (!gpGrid && (gpTick&8)) tile=460;
    }
    else if (part==3 && turn) tile=452;
    oamSet(slot,x-16,52+depth,3,turn<0,0,tile,paint);
}

static void drawGPHazards(void)
{
    u8 i,depth,slot,part;
    s16 gap,x;
    for (i=0;i<GP_CARS;++i)
    {
        slot=160+i*4;
        gap=trafficGap(i);
        if (gap < -100 || gap > 390) { oamSetVisible(slot,OBJ_HIDE); continue; }
        depth=(390-gap)/6;
        part=depth<22 ? 2 : depth<43 ? 3 : 4;
        x=gpProject(trafficLane(i),depth);
        gpSedan(slot,x,depth,part,((gpTick+gpPack*19+i*67)&128) ? -1 : 1,0,6);
    }
    oamSetVisible(168,OBJ_HIDE);
    for (i=0;i<GP_SLICKS;++i)
    {
        gap=(s16)slickRoad[i]-(s16)gpRoad;
        if (gap < -130 || gap>390) continue;
        depth=(390-gap)/6;
        x=gpProject(slickLanes[gpLap][i],depth);
        if (depth<29)
        {
            oamSetEx(168,OBJ_SMALL,OBJ_SHOW);
            oamSet(168,x-4,80+depth,3,0,0,212,5);
        }
        else
        {
            oamSetEx(168,OBJ_LARGE,OBJ_SHOW);
            gpSprite(168,x,86+depth,14,1);
        }
        break;
    }
}

static void drawGPFinish(void)
{
    s16 ahead=GP_LAP-(s16)gpRoad;
    u8 approach,depth;
    if (gpRoad<80) ahead=-(s16)gpRoad;
    if (ahead>480 || ahead<-79)
    {
        if (gpFinishDepth!=255) hideGPFinishFrom(GP_FINISH_OAM);
        gpFinishDepth=255;
        return;
    }
    approach=(480-ahead)>>2;
    depth=((u16)approach*approach)>>8;
    depth+=depth>>3;
    if (depth!=gpFinishDepth)
    {
        u16 start=gp_finish_offsets[depth];
        u16 bytes=gp_finish_offsets[depth+1]-start;
        memcpy(oamMemory+GP_FINISH_OAM,gp_finish_frames+start,bytes);
        hideGPFinishFrom(GP_FINISH_OAM+bytes);
        gpFinishDepth=depth;
    }
    if (depth>=40)
    {
        u8 top=50+depth+((gpTick>>3)&1);
        // The outer two cloth tiles of each flag flutter independently of its pole.
        oamMemory[GP_FINISH_OAM+5]=oamMemory[GP_FINISH_OAM+29]=top;
        oamMemory[GP_FINISH_OAM+13]=oamMemory[GP_FINISH_OAM+37]=top+8;
    }
}

// Keep the steam anchored to the stacks as HDMA pans the skyline.
static void drawGPAtmosphere(s16 car)
{
    u8 i;
    for (i=0;i<4;++i)
    {
        u8 t=(frame+i*13)&31;
        s16 x=(i&1 ? 50 : 41)+(gpCurvature>>1)+(t>>2);
        oamSet(64+i*4,x,50-(t>>2),3,i&1,0,229+(t>9)+(t>22),5);
    }
    if (gpSpin || gpSlow)
    {
        u8 t=frame&15;
        oamSet(80,car-12-(t>>1),141+t,3,0,0,229+(t>4)+(t>10),5);
        t^=8;
        oamSet(84,car+5+(t>>1),141+t,3,1,0,229+(t>4)+(t>10),5);
    }
    else if (gpBoost)
    {
        u8 flare=(frame>>1)&3;
        if (flare==3) flare=1;
        oamSet(80,car-10,145,3,0,0,245+flare,5);
        oamSet(84,car+2,145,3,1,0,247-flare,5);
    }
    else { oamSetVisible(80,OBJ_HIDE); oamSetVisible(84,OBJ_HIDE); }
}

static void drawFocus(void)
{
    u8 i,depth,part;
    s16 gap=(s16)gpPaul-(s16)gpDistance;
    s16 toGate=(gpRoad<1910 ? 1800 : 4050)-(s16)gpRoad;
    s16 lane=gpGateLane(gpRoad>=1910);
    s16 bottle=4890-(s16)gpRoad;
    s16 x,y;
    for (i=4;i<=28;i+=4) oamSetVisible(i,OBJ_HIDE);
    drawGPHazards();
    oamSetVisible(4,OBJ_HIDE);
    oamSetVisible(172,OBJ_HIDE);
    oamSetVisible(176,OBJ_HIDE);
    if (gpWheelFlight && phase==FOCUS_PLAY)
    {
        s16 t=GP_FLIGHT_TIME-gpWheelFlight;
        // Launch from the windshield, arc inward across the road and fall past the bumper.
        x=gpWheelLaunchX+(gpWheelLaunchX<128 ? t*2 : -t*2);
        y=127-3*t+t*t/10;
        oamSet(180,x-16,y-16,3,(t>>2)&1,(t>>3)&1,156,3);
    }
    else oamSetVisible(180,OBJ_HIDE);
    if (gpWheelIndex<GP_WHEELS)
    {
        s16 ahead=gpWheelRoad[gpWheelIndex]-(s16)gpRoad;
        if (ahead>=0 && ahead<=380)
        {
            depth=(380-ahead)/6;
            x=gpProject(gpWheelLane[gpLap][gpWheelIndex],depth);
            if (depth<28)
            {
                oamSetEx(4,OBJ_SMALL,OBJ_SHOW);
                oamSet(4,x-4,74+depth,3,0,0,228,5);
            }
            else
            {
                oamSetEx(4,OBJ_LARGE,OBJ_SHOW);
                gpSprite(176,x,83+depth,12,0);
                oamSet(4,x-16,59+depth+((frame>>3)&3),3,0,0,156,5);
            }
        }
    }
    {
        // One revolution per skid. Ease back through a shallow angle for the recovery.
        static const u16 spinTiles[]={4,388,384,204,396,392,396,204,384,388,4};
        u8 step=(42-gpSpin)>>2;
        u16 tile;
        u8 flip=gpLean<0;
        if (gpSpin)
        {
            tile=spinTiles[step];
            flip=(step>5)^(gpSkidDirection<0);
        }
        else if (gpLean>=4 || gpLean<=-4) tile=388;
        else if (gpLean) tile=4;
        else tile=0;
        x=gpProject(gpX,55);
        drawGPAtmosphere(x);
        oamSet(0,x-16,118,3,flip,0,tile,gpCharge==180 ? 7 : 4);
    }
    if (gpCloud) gpSprite(172,gpProject(gpCloudX,68),166+(55-gpCloud)/4,8,1);
    if (toGate>=-68 && toGate<340)
    {
        depth=(340-toGate)>>2;
        depth=(depth*depth)>>7;
        part=depth<14 ? 5 : depth<40 ? 6 : 7;
        gpSprite(8,gpProject(lane-33,depth),83+depth,part,1);
        gpSprite(12,gpProject(lane+33,depth),83+depth,part,1);
    }
    oamSetVisible(156,OBJ_HIDE);
    if (gap>=-12 || (gpBoardClock && gap>=-80))
    {
        depth=gap>=300 ? 0 : (300-gap)/5;
        lane=gpPaulLane;
        x=gpProject(lane,depth);
        gpSedan(16,x,depth,depth<18 ? 2 : depth<42 ? 3 : 4,gpPaulTurn,gpBoardClock || gpPaulSlow,5);
        if (gpBoardClock>15 && depth>=42)
            oamSet(156,x+12,84+depth-17,3,0,0,197,5);
    }
    else if (gap>=-180) gpSprite(28,212+(gpPaulLane-gpX)/8,37,13,0);
    {
        s16 stopGap=GP_STOP-(s16)gpDistance;
        for (i=144;i<=152;i+=4) oamSetVisible(i,OBJ_HIDE);
        if (stopGap>=-100 && stopGap<400)
        {
            depth=(400-stopGap)/6;
            y=79+depth;
            x=gpProject(91,depth);
            oamSet(152,x-4,y-8,3,0,0,195,5);
            if (!gpPassenger && (!gpBoardClock || gpBoardClock>18))
            {
                s16 walk=gpBoardClock ? (GP_BOARD_TIME-gpBoardClock)/6 : 0;
                x=gpProject(100-walk,depth);
                oamSet(144,x-4,y-16,3,0,0,193,5);
                oamSet(148,x-4,y-8,3,0,0,194,5);
            }
        }
    }
    if (gpLap==3 && bottle>=-85 && bottle<240)
    {
        depth=(240-bottle)>>2;
        x=gpProject(83,depth); y=83+depth;
        gpSprite(24,x,y,12,0);
        gpSprite(20,x,y-(bottle>0 ? bottle/12 : 0),bottle>0 && (frame&8) ? 10 : 9,1);
    }
    // Project a moving trail from the sedan's lane to the player's bumper.
    for (i=0;i<3;++i)
    {
        u8 slot=128+i*4;
        if (phase==FOCUS_PLAY && gap>0 && !gpPickingUp())
        {
            depth=24+((gpDistance/3+i*14)%42);
            oamSet(slot,gpProject(gpPaulLane,depth)-4,78+depth,3,0,0,142,5);
        }
        else oamSetVisible(slot,OBJ_HIDE);
    }

    for (i=0;i<4;++i)
    {
        u8 mark=gpDistance+i*64;
        const u8 *m=gp_markers+((u16)mark<<3);
        s16 center=124+gpScreenCurve[m[0]];
        y=74+m[0];
        oamSetAttr(32+i*8,center-m[2],y,m[1],0x3a);
        oamSetAttr(36+i*8,center+m[3],y,m[1],0x3a);
        mark+=32;
        m=gp_markers+((u16)mark<<3);
        center=124+gpScreenCurve[m[0]];
        y=74+m[0];
        oamSetAttr(96+i*8,center-m[4],y,gpBend==GP_RIGHT && m[0]>=24 ? 224 : m[6],0x3a);
        oamSetAttr(100+i*8,center+m[5],y,gpBend==GP_LEFT && m[0]>=24 ? 224 : m[6],0x7a);
    }
    drawGPFinish();
}

enum { HOUSE_TOP=78, HOUSE_MIDDLE=122, HOUSE_PLATE=166 };
static const u8 houseForks[]={24,96,160,232}, houseChips[]={60,128,196};
static u8 houseX,houseY,houseFloor,houseFacing,houseStep,houseTick;
static u8 waiterX,waiterY,waiterFloor,waiterPause,waiterStun,waiterRide,waiterFacing;
static u8 houseStage[3],houseCracks[3],houseFall[3],houseChain[3];
static u8 houseEaten,houseStrikes,houseScene,houseServed,housePoint;
enum { NO_CHIP=3, WAITER_CAUGHT=1, DATE_STOLE=2 };
static u8 waiterActive,dateTarget,dateTime,dateX,dateLeft;

static u8 platter, houseSeconds, houseClock;

static u8 plateFor(u8 stack)
{
    // The waiter reverses the belt for the final platter.
    if (!platter) return stack;
    if (platter==2) return stack ? stack-1 : 2;
    return stack==2 ? 0 : stack+1;
}

static void houseBoard(void)
{
    bgSetMapPtr(1,DOOR_OPEN_MAP,SC_32x32);
}

static u8 forkNear(u8 x)
{
    u8 i,best=0;
    for (i=1;i<4;++i)
        if (distance(x,houseForks[i])<distance(x,houseForks[best])) best=i;
    return houseForks[best];
}

static void houseHUD(void)
{
    char hud[]="P1 ATE 0/3 STRIKES 0/3 TIME 00";
    hud[1]+=platter;
    hud[7]+=houseEaten;
    hud[19]+=houseStrikes;
    hud[28]+=houseSeconds/10;
    hud[29]+=houseSeconds%10;
    if (houseSeconds<=5) hud[27]='!';
    gpLine(2,hud);
}

static void beginNachos(void)
{
    u8 i;
    if (phase==MENU)
    {
        platter=0;
        setScreenOff();
        dmaCopyVram(&nacho_tiles,DOOR_TILES,&nacho_tiles_end-&nacho_tiles);
        dmaCopyVram(&nacho_map,DOOR_OPEN_MAP,2048);

        // Two portrait maps above the font, two above the tile set.
        dmaCopyVram(&house_close_map,0x5800,4096);
        dmaCopyVram(&house_close_map+4096,0x3800,4096);
        dmaCopyVram(&house_sprites,0x2000,8192);
        dmaCopyCGram(&house_colors,96,32);
        dmaCopyCGram(&house_colors,208,32);
        bgSetGfxPtr(1,DOOR_TILES);bgSetMapPtr(1,DOOR_OPEN_MAP,SC_32x32);
        bgSetScroll(1,0,0);setScreenOn();
    }
    clearMenuText();
    houseBoard();
    phase=NACHO_PLAY;
    houseX=platter==2 ? 232 : 24;houseY=houseFloor=HOUSE_TOP;houseFacing=platter==2;
    waiterX=platter==2 ? 24 : 232;waiterY=waiterFloor=HOUSE_PLATE;
    houseSeconds=platter==2 ? 18 : platter ? 20 : 25;
    houseClock=snes_fps;
    houseEaten=houseStrikes=houseScene=houseTick=housePoint=houseServed=0;
    waiterPause=waiterStun=waiterRide=waiterFacing=waiterActive=0;
    dateTarget=NO_CHIP;
    dateTime=0;
    for (i=0;i<3;++i) houseStage[i]=houseCracks[i]=houseFall[i]=houseChain[i]=0;
    for (i=0;i<=72;i+=4) oamSetEx(i,i>=8 && i<=40 ? OBJ_SMALL : OBJ_LARGE,OBJ_HIDE);
    houseHUD();
    if (platter==2)
    {
        gpLine(4,"  <<<     <<<     <<<");
        gpLine(22,"LAST CALL! CHIPS SLIDE LEFT.");
        gpLine(24,"LEFTMOST WRAPS TO THE RIGHT.");
        return;
    }
    gpLine(22,platter ? "REFILL! CHIPS SLIDE RIGHT." : "EAT 3 BEFORE HE GRABS THEM!");
    gpLine(24,platter ? "RIGHTMOST WRAPS TO LEFT PLATE." : "CLIMB FORKS. A: EAT AT PLATE");
}

static void houseActor(u8 slot,u8 x,u8 feet,u8 tile,u8 flip)
{
    oamSet(slot,x-16,feet-30,3,flip,0,tile,5);
}

static void houseMove(u16 held)
{
    u8 fork=forkNear(houseX);
    houseStep=0;
    if (houseY==houseFloor && distance(houseX,fork)<=5)
    {
        if ((held&KEY_UP) && houseFloor>HOUSE_TOP) houseFloor-=44;
        else if ((held&KEY_DOWN) && houseFloor<HOUSE_PLATE) houseFloor+=44;
        if (houseY!=houseFloor) houseX=fork;
    }
    if (houseY!=houseFloor)
    {
        houseY+=houseY<houseFloor ? 2 : -2;houseStep=1;return;
    }
    if ((held&KEY_LEFT) && houseX>14) { houseX-=2;houseFacing=1;houseStep=1; }
    if ((held&KEY_RIGHT) && houseX<242) { houseX+=2;houseFacing=0;houseStep=1; }
}

static void houseWaiter(void)
{
    u8 aim;
    if (!waiterActive) return;
    if (waiterRide)
    {
        waiterY+=waiterRide;
        if (waiterY>=HOUSE_PLATE) { waiterY=HOUSE_PLATE;waiterRide=0; }
        return;
    }
    if (waiterStun) { --waiterStun;return; }
    if (waiterPause) { --waiterPause;return; }
    if (waiterY!=waiterFloor)
    {
        waiterY+=waiterY<waiterFloor ? 1 : -1;return;
    }
    aim=houseX;
    if (waiterFloor!=houseFloor)
    {
        // Intercept a distant player, but commit to a nearby fork once in range.
        aim=forkNear(houseEaten==2 ? housePoint :
                     distance(waiterX,houseX)>72 ? houseX : waiterX);
        if (waiterX==aim)
        {
            waiterFloor+=waiterY<houseFloor ? 44 : -44;
            waiterPause=houseEaten==2 ? 14 : 20;return;
        }
    }
    if (houseEaten<2 && (houseTick&3)==0) return;
    if (waiterX!=aim) { waiterFacing=waiterX>aim;waiterX+=waiterFacing ? -1 : 1; }
}

static void houseStrike(u8 chip,u8 cause)
{
    ++houseStrikes;
    houseScene=65;
    houseServed=cause;
    bgSetMapPtr(1,0x5c00,SC_32x32);
    houseHUD();
    if (houseStage[chip]!=3)
        houseStage[chip]=houseCracks[chip]=houseFall[chip]=houseChain[chip]=0;
    dateTarget=NO_CHIP;
    dateTime=0;
    houseX=platter==2 ? 232 : 24;
    houseY=houseFloor=HOUSE_TOP;
    waiterX=platter==2 ? 24 : 232;
    waiterY=waiterFloor=HOUSE_PLATE;
    waiterRide=waiterPause=0;
    waiterStun=55;
    gpLine(22,cause==DATE_STOLE ? "HE GOT THE LOADED ONE!" : "THE WAITER CAUGHT YOU!");
    gpLine(24,cause==DATE_STOLE ? "REBUILD THAT STACK." : "HE GETS A PLAIN CHIP.");
    spcPlaySound(SFX_HIT);
}

static void raceForChip(void)
{
    u8 i;
    if (dateTarget==NO_CHIP)
    {
        for (i=0;i<3;++i)
        {
            if (houseStage[i]!=2) continue;
            dateTarget=i;
            dateLeft=houseChips[plateFor(i)]<=128;
            dateX=dateLeft ? 238 : 18;
            // A two-tier drop gives the player time to climb the extra fork.
            dateTime=84-houseEaten*14+(houseChain[i] ? 30 : 0);
            if (platter) dateTime+=(platter==2 ? i==0 : i==2) ? 52 : 16;
            gpLine(22,plateFor(i)==0 ? "HE WANTS THE LEFT CHIP!" : plateFor(i)==1 ? "HE WANTS THE MIDDLE CHIP!" : "HE WANTS THE RIGHT CHIP!");
            gpLine(24,"BEAT HIM TO THE PLATE! A: EAT");
            break;
        }
        return;
    }
    i=dateTarget;
    if (--dateTime==0)
    {
        houseStrike(i,DATE_STOLE);
        return;
    }
    // Close the remaining distance in time to reach across the plate.
    if (dateTime>12)
    {
        s16 goal=houseChips[plateFor(i)]+(dateLeft ? 16 : -16);
        dateX+=(goal-(s16)dateX)/(dateTime-11);
    }
    else if (dateTime==12) gpLine(22,"HE'S REACHING! TAP A!");
}

static void updateNachos(u16 held,u16 pressed)
{
    u8 i,stage,bit,y;
    if (phase!=NACHO_PLAY)
    {
        if (phase==NACHO_LOSS && (pressed&KEY_START)) beginNachos();
        return;
    }
    ++houseTick;
    if (houseScene)
    {
        if (--houseScene==0)
        {
            if (houseStrikes==3)
            {
                phase=NACHO_LOSS;gpLine(22,"THREE STRIKES. CHECK PLEASE.");
                gpLine(24,"START RETRY     SELECT MENU");
            }
            else if (houseEaten==3)
            {
                if (platter<2)
                {
                    ++platter;
                    // Switch back to the booth for last call so the right-facing
                    // arrows on the second board never contradict the new belt.
                    setScreenOff();
                    if (platter==1)
                    {
                        dmaCopyVram(&refill_tiles,DOOR_TILES,&refill_tiles_end-&refill_tiles);
                        dmaCopyVram(&second_platter,DOOR_OPEN_MAP,2048);
                    }
                    else
                    {
                        dmaCopyVram(&nacho_tiles,DOOR_TILES,&nacho_tiles_end-&nacho_tiles);
                        dmaCopyVram(&nacho_map,DOOR_OPEN_MAP,2048);
                    }
                    setScreenOn();
                    beginNachos();
                    spcPlaySound(SFX_MENU);
                    return;
                }
                phase=NACHO_WIN;markClear();
                gpLine(22,"HIS PLATE: ONE BROKEN CORNER.");
                gpLine(24,replaying ? "START  /  LEVEL SELECT" : selection+1==SKETCH_COUNT ? "START  /  FINISH SEASON" : "START  /  NEXT LEVEL");
            }
            else
            {
                houseBoard();
                gpLine(22,houseEaten==2 ? "ONE LEFT! DODGE THE WAITER." : "THE WAITER HAS A NEW RULE.");
                gpLine(24,"BAIT HIM ONTO A CRACKED TIP.");
            }
        }
        return;
    }
    // Cutaways cost no time. Resolve the final playable frame before expiry.
    if (!houseClock)
    {
        --houseSeconds;
        houseHUD();
        if (!houseSeconds)
        {
            phase=NACHO_LOSS;
            bgSetMapPtr(1,0x5c00,SC_32x32);
            gpLine(22,"TIME UP! THE KITCHEN CLOSED.");
            gpLine(24,"START RETRY     SELECT MENU");
            spcPlaySound(SFX_HIT);
            return;
        }
        houseClock=snes_fps;
        if (houseSeconds<=5) spcPlaySound(SFX_MENU);
    }
    --houseClock;
    houseMove(held);
    if (!(houseTick&63)) housePoint=houseX;
    houseWaiter();
    for (i=0;i<3;++i)
    {
        stage=houseStage[i];
        if (houseFall[i])
        {
            if (--houseFall[i]==0)
            {
                houseStage[i]+=houseChain[i] ? 2 : 1;
                houseCracks[i]=0;
                spcPlaySound(SFX_PLATE);
                if (houseStage[i]==2) gpLine(22,"FULLY LOADED! EAT IT BELOW.");
            }
            continue;
        }
        if (stage==3 || distance(houseX,houseChips[stage==2 ? plateFor(i) : i])>15) continue;
        if (stage==2)
        {
            if (houseY!=HOUSE_PLATE || !(pressed&KEY_A)) continue;
            if (dateTarget==i) { dateTarget=NO_CHIP;dateTime=0; }
            houseStage[i]=3;++houseEaten;houseHUD();houseScene=75;houseServed=0;
            bgSetMapPtr(1,0x5c00,SC_32x32);
            housePoint=houseX;waiterStun=36;
            gpLine(22,houseEaten==1 ? "HIS PLATE: ONE BEAN." : houseEaten==2 ? "HIS PLATE: A FLECK OF CHEESE." : "HIS PLATE: ONE BROKEN CORNER.");
            gpLine(24,houseEaten==1 ? "HE WHISPERS TO THE WAITER." : "HE ASKED FOR THE HOUSE RULE.");
            if (houseEaten==3 && platter==1)
            {
                gpLine(22,"HE WANTS TO SWITCH SEATS.");
                gpLine(24,"THE BELT NOW RUNS LEFT!");
                houseScene=140;
            }
            if (houseEaten==3 && !platter)
            {
                gpLine(22,"HE ORDERED A SECOND PLATTER.");
                gpLine(24,"IT HAS A CONVEYOR BELT.");
                houseScene=140;
            }
            spcPlaySound(SFX_CHOMP);return;
        }
        y=stage ? HOUSE_MIDDLE : HOUSE_TOP;
        if (houseY!=y || houseFloor!=y) continue;
        bit=houseX+5<houseChips[i] ? 1 : houseX>houseChips[i]+5 ? 4 : 2;
        houseCracks[i]|=bit;
        if (houseCracks[i]==7)
        {
            houseFall[i]=22;spcPlaySound(SFX_SNAP);
            if (!waiterActive)
            {
                waiterActive=1;
                gpLine(22,"HERE COMES THE WAITER!");
            }
            if (!waiterStun && distance(waiterX,houseChips[i])<=22 && distance(waiterY,y)<=6)
            {
                houseChain[i]=stage==0;waiterFloor=HOUSE_PLATE;waiterRide=stage ? 2 : 4;
                waiterStun=80;gpLine(22,"WAITER SPECIAL! EXTRA CHEESE!");
            }
        }
    }
    if (waiterActive && !waiterStun && distance(waiterX,houseX)<7 && distance(waiterY,houseY)<9)
    {
        houseStrike(houseX<94 ? 0 : houseX<162 ? 1 : 2,WAITER_CAUGHT);
        return;
    }
    raceForChip();
}

static void drawNachos(void)
{
    u8 i,j,slot,y,stage,t;
    if (houseScene || phase!=NACHO_PLAY)
    {
        for (i=0;i<=72;i+=4) oamSetVisible(i,OBJ_HIDE);
        // Double blink before the reaction. No graphics uploads mid-frame.
        if ((houseScene>44 && houseScene<51) || (houseScene>27 && houseScene<34))
            bgSetMapPtr(1,0x3800,SC_32x32);
        else if (houseScene<27)
            bgSetMapPtr(1,houseServed ? 0x3c00 : 0x5c00,SC_32x32);
        else
            bgSetMapPtr(1,0x5800,SC_32x32);
        houseActor(48,108-(houseServed && houseScene>30 ? houseScene-30 : 0),153,
                   houseServed==DATE_STOLE ? 76 : houseServed ? 140 : 128+houseEaten*4,0);
        return;
    }
    houseActor(0,houseX,houseY,houseStep && (houseTick&8) ? 4 : 0,houseFacing);
    if (waiterActive) houseActor(4,waiterX,waiterY,waiterPause || (houseTick&8) ? 12 : 8,waiterFacing);
    else oamSetVisible(4,OBJ_HIDE);
    if (dateTarget!=NO_CHIP)
    {
        houseActor(44,dateX,HOUSE_PLATE,dateTime<=12 ? 204 : (houseTick&8) ? 196 : 192,dateLeft);
        oamSet(40,houseChips[plateFor(dateTarget)]-4,138+((houseTick>>3)&1),3,0,0,201,5);
    }
    else
    {
        oamSetVisible(40,OBJ_HIDE);
        houseActor(44,164,54,houseEaten>=2 ? 196 : 192,houseEaten>=2 && housePoint<128);
    }
    houseActor(48,197,54,128+houseEaten*4,0);
    for (i=0;i<3;++i)
    {
        stage=houseStage[i];slot=52+i*4;
        if (stage==3) oamSetVisible(slot,OBJ_HIDE);
        else
        {
            s16 x=houseChips[stage==2 ? plateFor(i) : i];
            y=HOUSE_TOP+stage*44;t=22-houseFall[i];
            if (platter && houseFall[i] && (stage==1 || houseChain[i]))
            {
                if (platter==2)
                {
                    x-=t*3;
                    if (x<28) x+=204;
                }
                else
                {
                    x+=t*3;
                    if (x>228) x-=204;
                }
            }
            if (houseFall[i]) y+=t*(houseChain[i] ? 4 : 2);
            houseActor(slot,x,y,stage==2 ? 76 : stage || (houseChain[i] && t>=11) ? 72 : 64,0);
        }
        if (!stage && !(houseChain[i] && houseFall[i]<=11)) houseActor(64+i*4,houseChips[i],HOUSE_MIDDLE,68,0);
        else oamSetVisible(64+i*4,OBJ_HIDE);
        for (j=0;j<3;++j)
        {
            slot=8+(i*3+j)*4;
            if (houseFall[i] && (stage || houseChain[i]) && houseFall[i]>6)
            {
                // Strings stretch from the edge of the basket as the cheese falls.
                oamSet(slot,houseChips[i]-12+j*8,HOUSE_MIDDLE-8+((22-houseFall[i])>>1)+j*2,3,0,0,232+j,5);
            }
            else if (stage<2 && (houseCracks[i]&(1<<j)) && !houseFall[i])
                oamSet(slot,houseChips[i]-13+j*10,HOUSE_TOP+stage*44-7,3,0,0,200,5);
            else oamSetVisible(slot,OBJ_HIDE);
        }
    }

}

// Biker Guy. One sighting on each half of the block, with a clean run
// required all the way to the last fence. Keep items ordered by distance.
enum { ROAD_LENGTH=1664, RIDE_SECS=45, BIKE_X=54, STREET_SLOTS=16, BARRIER=0, RAMP, FIND, SKY };
struct StreetItem { s16 x; u8 lane, kind; };
static const struct StreetItem streets[7][STREET_SLOTS]={
    {{206,1,FIND},{364,1,BARRIER},{478,0,RAMP},{532,1,BARRIER},{700,0,BARRIER},
     {914,0,BARRIER},{1080,1,BARRIER},{1200,0,RAMP},{1256,0,SKY},{1400,0,BARRIER},{1550,1,BARRIER}},
    {{190,1,BARRIER},{262,0,FIND},{385,0,BARRIER},{500,1,RAMP},{596,0,BARRIER},{713,1,BARRIER},
     {915,1,BARRIER},{1050,0,BARRIER},{1150,1,RAMP},{1204,1,SKY},{1320,0,BARRIER},{1490,0,BARRIER},{1490,1,BARRIER}},
    {{188,1,RAMP},{242,1,SKY},{286,0,BARRIER},{397,1,BARRIER},{480,0,BARRIER},{730,1,BARRIER},
     {915,0,BARRIER},{915,1,BARRIER},{1110,1,BARRIER},{1255,0,BARRIER},{1300,1,FIND},{1400,1,BARRIER},{1560,0,BARRIER}},
    {{185,0,RAMP},{238,0,SKY},{238,1,BARRIER},{412,0,BARRIER},{510,1,RAMP},{608,0,BARRIER},{716,1,BARRIER},{716,0,BARRIER},
     {910,1,BARRIER},{1040,0,RAMP},{1094,0,SKY},{1094,1,BARRIER},{1284,0,BARRIER},{1400,1,BARRIER},{1540,0,BARRIER},{1540,1,BARRIER}},
    {{184,1,RAMP},{238,1,SKY},{282,0,BARRIER},{413,1,BARRIER},{504,0,RAMP},{558,1,BARRIER},{710,0,BARRIER},{710,1,BARRIER},
     {915,0,BARRIER},{915,1,BARRIER},{1080,1,RAMP},{1134,1,SKY},{1134,0,BARRIER},{1338,1,BARRIER},{1510,0,BARRIER},{1510,1,BARRIER}},
    // Collect both halves. Stay high on six for the bus, low on seven for the car.
    {{202,0,RAMP},{256,0,SKY},{256,1,BARRIER},{430,0,BARRIER},{566,0,BARRIER},
     {720,0,BARRIER},{720,1,BARRIER},{938,0,BARRIER},{1090,1,FIND},{1160,0,BARRIER},
     {1300,1,BARRIER},{1520,0,BARRIER},{1520,1,BARRIER}},
    {{194,0,BARRIER},{246,1,FIND},{400,1,BARRIER},{568,0,RAMP},{624,1,BARRIER},
     {756,0,BARRIER},{756,1,BARRIER},{938,1,BARRIER},{1090,0,RAMP},{1144,0,SKY},
     {1144,1,BARRIER},{1320,0,BARRIER},{1510,0,BARRIER},{1510,1,BARRIER}}
};
static const char *bikeGoal[]={
    "1 / MOTORCYCLE", "2 / BICYCLE", "3 / CAR", "4 / BUS", "5 / STROLLER",
    "6 / BUS + BICYCLE", "7 / CAR + STROLLER"
};
static const char *bikeWow[]={
    "NOW THAT IS A MOTORCYCLE!", "WHERE DID THE MOTOR GO?!",
    "TWO BIKES AND A TINY HOUSE!", "THAT HOUSE HAS A WHOLE TOWN!",
    "THE LITTLE GUY HAS ONE TOO!", "ONE WITH A WHOLE BUS ROUTE!",
    "THE BABY DRIVES THE CAR?!"
};
static u16 bikeRoad, bikeScroll;
static u8 bikeBlock, bikeGot, bikeLogged, bikeClock, bikeSecs, bikeStarted;
static u8 bikeY, bikeJump, bikeRamp, bikeAir, bikeCheer;

static void bikeHUD(void)
{
    char score[]="FOUND 0/9  NO CRASHES  TIME 00";
    score[6]+=bikeBlock+bikeGot+(bikeBlock==6);
    score[28]+=bikeSecs/10;
    score[29]+=bikeSecs%10;
    gpLine(2,score);
}

static void bikePrompt(void)
{
    gpLine(4,bikeGoal[bikeBlock]);
    if (bikeBlock>=5)
    {
        gpLine(22,"TWO TARGETS! GET BOTH ARROWS.");
        gpLine(24,"B GAS   UP/DOWN LANES   A HOP");
        return;
    }
    if (bikeBlock>=3)
    {
        gpLine(22,"TOP SPEED! JUMP DOUBLE FENCES");
        gpLine(24,"B GAS   UP/DOWN LANES   A HOP");
        return;
    }
    gpLine(22,"RIDE INTO THE GOLD ARROWS.");
    gpLine(24,"B GAS   UP/DOWN LANES   A HOP");
}

// Scroll the skyline above a fixed road. Sprites use actual course distance.
static void bikePan(void)
{
    dmaMemory table;
    table.mem.p=&biker_scroll+((bikeScroll%3072)<<3);
    REG_A1T6LH=table.mem.c.addr;
    REG_A1B6=table.mem.c.bank;
}

static void beginBiker(void)
{
    u8 i;
    if (phase==MENU)
    {
        setScreenOff();
        dmaCopyVram(&biker_town_tiles,DOOR_TILES,&biker_town_tiles_end-&biker_town_tiles);
        dmaCopyVram(&biker_town_map,ROOM_MAP,4096);
        dmaCopyVram(&biker_objs,0x2000,8192);
        dmaCopyCGram(&biker_town_colors,48,128);
        dmaCopyCGram(&biker_colors,176,96);
        bgSetGfxPtr(1,DOOR_TILES);
        bgSetMapPtr(1,ROOM_MAP,SC_64x32);
        setScreenOn();
    }
    phase=BIKE_PLAY;
    bikeRoad=bikeScroll=bikeBlock=bikeLogged=bikeGot=bikeStarted=0;
    bikeRamp=bikeJump=bikeAir=bikeCheer=0;
    bikeSecs=RIDE_SECS;
    bikeClock=snes_fps;
    bikeY=172;
    for (i=0;i<=60;i+=4) oamSetEx(i,i<=32 ? OBJ_LARGE : OBJ_SMALL,OBJ_HIDE);
    bgSetScroll(1,0,0);
    bikeHUD();
    bikePrompt();
    gpLine(22,"HOLD B. 7 BLOCKS / 9 SIGHTS!");
    REG_DMAP6=2;
    REG_BBAD6=0x0f;
    bikePan();
    WaitForVBlank();
    REG_HDMAEN=HDMA_CHANNEL6;
}

static void bikeLoss(void)
{
    phase=BIKE_LOSS;
    spcPlaySound(bikeSecs ? SFX_SKID : SFX_HIT);
    gpLine(4,"RIDE OVER!");
    gpLine(22,bikeSecs ? "WIPEOUT! BACK TO BLOCK ONE." : "TOO LATE! THE SHIP LEFT.");
    gpLine(24,"START RESTART    SELECT MENU");
}

// Earlier streets have a second chance at the same sighting. In the
// last two streets keep each discovery across a missed-target loop.
static u8 bikeFlag(const struct StreetItem *item)
{
    return bikeBlock>=5 && item->x>800 ? 2 : 1;
}

static void updateBiker(u16 held,u16 pressed)
{
    const struct StreetItem *item;
    u8 i,speed;
    if (phase!=BIKE_PLAY)
    {
        if (phase==BIKE_LOSS && (pressed&KEY_START)) beginBiker();
        return;
    }
    if (!bikeStarted)
    {
        if (!(held&KEY_B)) return;
        bikeStarted=1;
        bikePrompt();
        spcPlaySound(SFX_IGNITION);
    }
    if (!--bikeClock)
    {
        bikeClock=snes_fps;
        --bikeSecs;
        bikeHUD();
        if (!bikeSecs) { bikeLoss(); return; }
        if (bikeSecs<=5) spcPlaySound(SFX_MENU);
    }
    if (bikeCheer) --bikeCheer;
    if (!bikeJump)
    {
        if ((held&KEY_UP) && bikeY>144) bikeY-=4;
        if ((held&KEY_DOWN) && bikeY<172) bikeY+=4;
        if (pressed&KEY_A) { bikeJump=36; spcPlaySound(SFX_JUMP); }
    }
    // Coasting now matches the former starting throttle.
    speed=3;
    if ((held&KEY_B) || bikeJump)
    {
        speed=5;
        if (bikeBlock==2) speed+=frame&1;
        if (bikeBlock>=3) speed=6;
    }
    bikeRoad+=speed;
    bikeScroll+=speed;
    // Keep ramp crests near the gold arrows at the faster road speed.
    if (bikeJump)
    {
        u8 step=2+(bikeBlock<2 ? (frame&3)==0 : frame&1);
        bikeJump=bikeJump>step ? bikeJump-step : 0;
    }
    if (bikeRamp) bikeAir=bikeJump*(56-bikeJump)>>4;
    else bikeAir=bikeJump*(36-bikeJump)/12;
    if (!bikeJump) bikeRamp=0;
    item=streets[bikeBlock];
    for (i=0;i<STREET_SLOTS && item->x;++i,++item)
    {
        s16 ahead=item->x-bikeRoad;
        if (ahead>21) break;
        if (ahead< -21) continue;
        if (distance(bikeY,item->lane ? 172 : 144)>(item->kind==BARRIER ? 14 : 13)) continue;
        if (item->kind==RAMP)
        {
            if (!bikeJump && ahead<=6 && ahead>6-speed)
            {
                bikeJump=56; bikeRamp=1;
                spcPlaySound(SFX_JUMP);
            }
        }
        else if (item->kind==BARRIER)
        {
            if (ahead<=14 && ahead>=-14 && bikeAir<15)
            {
                bikeLoss();
                return;
            }
        }
        else if (!(bikeLogged&bikeFlag(item)) && (item->kind==SKY ? bikeAir>=36 : bikeAir<=18))
        {
            bikeLogged|=bikeFlag(item);
            ++bikeGot; bikeCheer=48;
            bikeHUD();
            gpLine(4,bikeBlock>=5 && bikeGot==1 ? "ONE MORE! FIND THE ARROW!" : "LOGGED! FINISH THE BLOCK.");
            gpLine(22,bikeWow[bikeBlock]);
            spcPlaySound(SFX_DISCOVERY);
        }
    }
    if (bikeRoad>=ROAD_LENGTH)
    {
        bikeRoad=0;
        if (bikeGot<(bikeBlock>=5 ? 2 : 1))
        {
            gpLine(22,"MISSED ONE? CIRCLE THE BLOCK.");
            gpLine(4,bikeGoal[bikeBlock]);
            spcPlaySound(SFX_BRAKE);
        }
        else if (bikeBlock==6)
        {
            phase=BIKE_WIN;
            markClear();
            gpLine(4,"REPORT TO THE MOTHERSHIP");
            gpLine(22,"EARTH HAS MOTORCYCLES. A LOT.");
            gpLine(24,replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
        }
        else
        {
            ++bikeBlock;
            bikeLogged=bikeGot=0;
            bikePrompt();
        }
    }
}

static void drawBiker(void)
{
    static const u8 tiles[]={0,4,8,12,64,68,72,76,128,132,136,140,192,196,200,204};
    const struct StreetItem *item=streets[bikeBlock];
    u8 slot=4,arrow=40,i;
    u8 pose=bikeStarted ? (frame>>3)&1 : 0;
    if (phase==BIKE_WIN)
    {
        u8 lift=(frame>>3)&3;
        oamSetEx(36,OBJ_LARGE,OBJ_SHOW);
        oamSet(0,96,48+lift,3,0,0,204,4);
        oamSet(4,128,48+lift,3,1,0,204,4);
        for (i=0;i<5;++i)
            oamSet(8+i*4,26+43*i,92+((frame+i*4)>>3&1),3,0,0,tiles[6+i],4);
        for (i=0;i<3;++i)
            oamSet(28+i*4,70+42*i,137-((frame+i*4)>>2&3),3,i==2,0,68,3);
        for (i=40;i<=60;i+=4) oamSetVisible(i,OBJ_HIDE);
        return;
    }
    if (phase==BIKE_LOSS) pose=4;
    else if (bikeJump) pose=bikeJump>(bikeRamp?28:18) ? 2 : 3;
    else if (bikeCheer) pose=5;
    oamSet(0,BIKE_X-16,bikeY-32-bikeAir,3,0,0,tiles[pose],3);
    if (bikeStarted && !bikeJump && phase==BIKE_PLAY)
        oamSet(36,30-((frame>>2)&7),bikeY-7,3,0,0,192+((frame>>3)&3),5);
    else oamSetVisible(36,OBJ_HIDE);
    for (i=0;i<STREET_SLOTS && item->x;++i,++item)
    {
        s16 x=BIKE_X+item->x-bikeRoad;
        u8 y=item->lane ? 172 : 144;
        if (x>271) break;
        if (x< -15) continue;
        if (item->kind>=FIND)
        {
            if (bikeLogged&bikeFlag(item)) continue;
            if (item->kind==SKY) y-=48;
            oamSet(arrow,x-4,y-39,3,0,0,196,5);
            arrow+=4;
            if (bikeBlock>=5)
            {
                u8 part=bikeBlock==5 ? (item->x<800 ? 9 : 7) : (item->x<800 ? 8 : 10);
                oamSet(slot,x-16,y-32,3,0,0,tiles[part],4);
            }
            else oamSet(slot,x-16,y-32,3,0,0,tiles[6+bikeBlock],4);
        }
        else oamSet(slot,x-16,y-32,3,0,0,item->kind==RAMP ? 200 : 140,4);
        slot+=4;
    }
    if (bikeCheer && phase==BIKE_PLAY)
    {
        // One short glint follows the rider rather than flashing across both lanes.
        oamSet(arrow,BIKE_X+10,bikeY-36-bikeAir-((48-bikeCheer)>>2),3,
               0,0,bikeCheer>16 ? 197 : 198,5);
        arrow+=4;
    }
    for (;slot<=32;slot+=4) oamSetVisible(slot,OBJ_HIDE);
    for (;arrow<=60;arrow+=4) oamSetVisible(arrow,OBJ_HIDE);
}

// Instagram: the caption cuts to a four-heat county fair eating contest.
static u8 hogHeat, hogScore[3], hogChew[3], hogPace[3], hogGoal;
static u8 hogTick, hogLow, hogHigh, hogFull, hogGulp, hogStun, hogRest, hogWait;
static const u8 hogTempo[]={94,82,74,71};
static u16 hogPoints,hogPlate;

static void hogScores(void)
{
    char s[]="  00/00     00/00     00/00";
    u8 i,j=2;
    for (i=0;i<3;++i)
    {
        s[j]+=hogScore[i]/10;
        s[j+1]+=hogScore[i]%10;
        s[j+3]+=hogGoal/10;
        s[j+4]+=hogGoal%10;
        j+=10;
    }
    gpLine(2,s);
}

static void hogTarget(void)
{
    hogLow=10;
    if (hogHeat)
        hogLow=(hogScore[1]&1) ? 6 : 16;
    if (hogHeat==3)
    {
        static const u8 zones[]={3,18,9,22,5,14};
        hogLow=zones[hogScore[1]/3];
    }
    hogHigh=hogLow+9-hogHeat;
}

static void hogMeter(void)
{
    char prompt[]="HEAT 1/4   A IN GOLD   BITES 0";
    prompt[5]+=hogHeat;
    prompt[29]+=hogFull;
    if (hogFull==3) gpLine(26,"   HOLD B TO FILL THE METER");
    else if (hogStun) gpLine(26,"   BURP! WAIT FOR THE STAR");
    else gpLine(26,prompt);
}

static void beginHog(void)
{
    u8 i;
    if (phase==MENU)
    {
        setScreenOff();
        dmaCopyVram(&hog_tiles,DOOR_TILES,&hog_tiles_end-&hog_tiles);
        dmaCopyVram(&hog_map,0x5c00,2048);
        dmaCopyVram(&hog_objs,0x2000,8192);
        dmaCopyVram(&hog_arrow,0x37a0,192);
        dmaCopyVram(&hog_food,0x3800,4096);
        dmaCopyCGram(&hog_colors,64,96);
        dmaCopyCGram(&hog_paint,176,96);
        dmaCopyCGram(&hog_ink,224,32);
        for (i=64;i<=180;i+=4) oamSetEx(i,OBJ_SMALL,OBJ_HIDE);
        bgSetGfxPtr(1,DOOR_TILES);
        bgSetMapPtr(1,0x5c00,SC_32x32);
        bgSetScroll(1,0,0);
        for (i=0;i<=60;i+=4) oamSetEx(i,OBJ_LARGE,OBJ_HIDE);
        hogHeat=0;
        setScreenOn();
    }
    phase=HOG_PLAY;
    if (!hogHeat) hogPoints=0;
    hogPlate=0;
    hogGoal=hogHeat==3 ? 18 : 12+3*hogHeat;
    for (i=0;i<3;++i)
    {
        hogScore[i]=hogChew[i]=0;
        hogPace[i]=hogTempo[hogHeat]+i*9;
    }
    hogTick=hogFull=hogGulp=hogStun=hogRest=hogWait=0;
    hogTarget();
    gpLine(24,"");
    hogScores();
    gpLine(4,"  BELLE    > YOU <    DOLLY");
    gpLine(22,"  TAP A WHEN STAR HITS GOLD");
    hogMeter();
}

static void updateHog(u16 held,u16 pressed)
{
    u8 i,pos;
    if (phase==HOG_LOSS)
    {
        if (pressed&KEY_START) beginHog();
        return;
    }
    if (phase!=HOG_PLAY) return;
    if (hogWait)
    {
        if (!--hogWait) { ++hogHeat; beginHog(); }
        return;
    }
    for (i=0;i<3;++i) if (hogChew[i]) --hogChew[i];
    if (hogStun) --hogStun;
    else if (hogFull==3)
    {
        if (held&KEY_B)
        {
            if (++hogGulp==28)
            {
                hogGulp=hogFull=0;
                hogScore[1]+=3;
                hogScores();
                hogTarget();
                spcPlaySound(SFX_BURP);
                if (hogScore[1]==hogGoal)
                {
                    gpLine(26,"");
                    hogPoints+=hogPlate+100*(hogGoal-hogScore[0]);
                    if (hogHeat==3)
                    {
                        phase=HOG_WIN;
                        markClear();
                        gpLine(22,"   BEST HOG! TAG BOTH FRIENDS.");
                        gpLine(24,replaying ? "    START  /  LEVEL SELECT" : "     START  /  NEXT LEVEL");
                    }
                    else
                    {
                        hogWait=96;
                        spcPlaySound(SFX_RIBBON);
                        gpLine(22,hogHeat==2 ? "  FINAL HEAT! ZONE SCRAMBLE" : hogHeat ? "   TWO DOWN! KEEP CHEWING" : "   HEAT WON! SECONDS ANYONE?");
                        gpLine(24,"    WATCH THE ZONE SHIFT!");
                    }
                    return;
                }
            }
        }
        else hogGulp=0;
    }
    else
    {
        pos=1+(hogTick>>1);
        if ((pressed&KEY_A) && !hogRest)
        {
            if (pos>=hogLow && pos<hogHigh)
            {
                hogPlate+=200-20*distance(pos,(hogLow+hogHigh)/2);
                ++hogFull;
                hogChew[1]=15;
                hogRest=1;
                spcPlaySound(SFX_SNARF);
            }
            else
            {
                hogStun=32;
                spcPlaySound(SFX_BURP);
            }
        }
        if (++hogTick==56) hogRest=hogTick=0;
    }
    // Opposite spurts of speed make the lead change during each plate.
    for (i=0;i<3;i+=2)
    {
        if (--hogPace[i]) continue;
        ++hogScore[i];
        hogChew[i]=16;
        hogPace[i]=hogTempo[hogHeat]+(((hogScore[i]+i)&2) ? 12 : -12);
        hogScores();
        if (hogScore[i]==hogGoal)
        {
            phase=HOG_LOSS;
            spcPlaySound(SFX_HIT);
            gpLine(22,i ? "    DOLLY ATE THE LAST BITE!" : "    BELLE BEAT YOU TO IT!");
            gpLine(24,"    START  /  RETRY HEAT");
            gpLine(26,"       SELECT  /  MENU");
            return;
        }
    }
    if (hogStun) gpLine(22,"      MISSED YOUR BITE!");
    else if (hogFull==3) gpLine(22,"     SWALLOW ALL 3 BITES!");
    else if (hogRest) gpLine(22,"     CHOMP! NEXT PASS...");
    else gpLine(22,"  TAP A WHEN STAR HITS GOLD");
    hogMeter();
}

static void drawHog(void)
{
    static const u8 poses[]={0,8,128,136};
    u8 i,x=16,y,t,slot=0,pose,left;
    for (i=0;i<3;++i)
    {
        y=62+((frame+i*8)>>4&1);
        pose=0;
        left=hogGoal-hogScore[i];
        if (!left) { pose=3; y-=((frame>>2)&3); }
        else if (hogChew[i]>5) { pose=1; y=64; }
        else if (hogChew[i] || (i==1 && (hogFull || hogStun))) pose=2;
        if (i==1 && hogStun) y-=hogStun&3;
        t=poses[pose];
        oamSet(slot,x,y,3,0,0,t,3+i);
        oamSet(slot+4,x+32,y,3,0,0,t+4,3+i);
        oamSet(slot+8,x,y+32,3,0,0,t+64,3+i);
        oamSet(slot+12,x+32,y+32,3,0,0,t+68,3+i);
        if (i==1) left-=hogFull;
        if (left)
        {
            t=(left-1)>>2;
            oamSet(slot+16,x+16,128,3,0,0,t==4 ? 448 : 384+4*t,3+i);
        }
        else if (hogScore[i]==hogGoal) oamSet(slot+16,x+16,128,3,0,0,452,3+i);
        else oamSetVisible(slot+16,OBJ_HIDE);
        slot+=20;
        x+=80;
    }
    if (phase==HOG_WIN) oamSet(60,112,35,3,0,0,460,4);
    else oamSetVisible(60,OBJ_HIDE);
    // Keep the marker in front of the gold band, including at either edge.
    if (phase!=HOG_PLAY || hogWait)
    {
        for (i=64;i<=180;i+=4) oamSetVisible(i,OBJ_HIDE);
        return;
    }
    if (hogFull<3)
    {
        x=16+(hogTick>>1)*8;
        oamSet(64,x,184,3,0,0,381,6);
        oamSet(68,x,192,3,0,0,hogStun ? 383 : 382,6);
    }
    else
    {
        oamSetVisible(64,OBJ_HIDE);
        oamSetVisible(68,OBJ_HIDE);
    }
    for (i=1;i<=28;++i)
    {
        u16 tile=378;
        if (hogFull==3)
        {
            if (i<=hogGulp) tile=380;
        }
        else if (i>=hogLow && i<hogHigh) tile=379;
        oamSet(68+i*4,8+i*8,192,3,0,0,tile,6);
    }
}

// Four beats for the demonstration, four for the reply. Each chart cell
// is an eighth note. Only the player's reply appears on the timing rail.
enum { LEAN_L=1, LEAN_R, REACH, PULL, FLUB, TUG_GOAL=54, TUG_TOTAL=68 };
static const u8 tugChart[16][8]={
    {1,0,2,0,0,0,4,0}, {2,0,1,0,0,0,4,0},
    {3,0,0,0,4,0,4,0}, {1,0,0,0,2,0,3,0},
    {1,0,2,0,3,0,4,0}, {4,0,4,0,1,0,2,0},
    {2,0,3,0,1,0,4,0}, {3,0,1,0,3,0,2,0},
    {1,2,0,0,3,0,4,4}, {2,0,1,2,3,0,4,0},
    {4,0,3,0,2,1,4,0}, {1,2,3,0,4,0,4,0},
    {4,0,1,2,0,3,4,0}, {3,2,0,1,4,0,2,0},
    {2,0,4,3,1,0,0,4}, {1,2,0,3,0,4,0,4}
};
static const u16 tugKeys[]={0,KEY_LEFT,KEY_RIGHT,KEY_UP,KEY_A};
static u8 tugPhrase,tugTick,tugIndex,tugHit,tugPerfect,tugMiss,tugPose,tugHold,tugCombo;
static u8 tugLead;

static void tugHUD(void)
{
    char s[]="TAKE 00/16   HIT 00   RUN 00";
    s[5]+=(tugPhrase+1)/10;
    s[6]+=(tugPhrase+1)%10;
    s[17]+=tugHit/10;
    s[18]+=tugHit%10;
    s[26]+=tugCombo/10;
    s[27]+=tugCombo%10;
    gpLine(1,s);
}

static void tugNext(void)
{
    while (tugIndex<8 && !tugChart[tugPhrase][tugIndex]) ++tugIndex;
}

static void tugDemo(void)
{
    tugIndex=0;
    tugNext();
    tugHUD();
    gpLine(22,tugPhrase>=12 ? "  ENCORE! COPY THE SIDES!" : "  WATCH THE SIDES. COPY NEXT!");
    gpLine(24,"    YOU ARE IN THE MIDDLE");
    gpLine(26," LEFT / RIGHT / UP    A: TUG");
}

static void beginTug(void)
{
    u8 i;
    if (phase==MENU)
    {
        setScreenOff();
        dmaCopyVram(&tug_tiles,DOOR_TILES,&tug_tiles_end-&tug_tiles);
        dmaCopyVram(&tug_map,0x5c00,2048);
        dmaCopyVram(&tug_objs,0x2000,8192);
        dmaCopyVram(&tug_extra,0x3800,4096);
        dmaCopyVram(&tug_notes,0x3600,1024);
        dmaCopyCGram(&tug_colors,64,96);
        dmaCopyCGram(&tug_paint,176,128);
        dmaCopyCGram(&tug_ink,240,32);
        oamInitGfxAttr(0x2000,OBJ_SIZE16_L64);
        bgSetGfxPtr(1,DOOR_TILES);
        bgSetMapPtr(1,0x5c00,SC_32x32);
        bgSetScroll(1,0,0);
        for (i=0;i<=40;i+=4) oamSetEx(i,i<12 ? OBJ_LARGE : OBJ_SMALL,OBJ_HIDE);
        setScreenOn();
    }
    phase=TUG_PLAY;
    tugPhrase=tugTick=tugHit=tugMiss=tugPerfect=tugPose=tugHold=tugCombo=0;
    gpLine(2,"");
    tugLead=60;
    tugDemo();
    gpLine(22,"     TC TUGGERS COMMERCIAL");
    // Prime the SPC timer silently. First playback after module loading
    // has variable startup latency. Restart on the first visible beat.
    spcPlay(0);
    spcSetModuleVolume(0);
}

static void tugGrade(u8 pose,s16 delta,u16 input)
{
    if (input!=tugKeys[pose] || delta< -5 || delta>5)
    {
        tugPose=FLUB;
        ++tugMiss;
        tugCombo=0;
        spcPlaySound(SFX_FLUB);
        if (!input) gpLine(24,"           MISSED!");
        else if (delta< -5) gpLine(24,"          TOO EARLY!");
        else gpLine(24,"          WRONG MOVE!");
    }
    else
    {
        tugPose=pose;
        ++tugHit;
        ++tugCombo;
        spcPlaySound(pose==PULL ? SFX_TUG : SFX_CLAP);
        if (delta>=-2 && delta<=2)
        {
            ++tugPerfect;
            gpLine(24,"           PERFECT!");
        }
        else gpLine(24,delta<0 ? "       GOOD! A BIT EARLY" : "       GOOD! A BIT LATE");
    }
    tugHold=11;
    ++tugIndex;
    tugNext();
    tugHUD();
}

static void updateTug(u16 pressed)
{
    s16 delta;
    u16 input=pressed&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_A|KEY_DOWN);
    if (phase!=TUG_PLAY)
    {
        if (phase==TUG_LOSS && (pressed&KEY_START)) beginTug();
        return;
    }
    if (tugLead)
    {
        --tugLead;
        if (tugLead==20) spcStop();
        if (!tugLead)
        {
            spcPlay(0);
            spcSetModuleVolume(255);
            tugDemo();
        }
        return;
    }
    // Correct the SPC clock drift during demos, never inside input windows.
    if (tugTick==40 && (tugPhrase==1 || tugPhrase==3 || tugPhrase==5 ||
                        tugPhrase==7 || tugPhrase==10 || tugPhrase==13 || tugPhrase==15)) ++tugTick;
    if (tugHold && !--tugHold) tugPose=0;
    if (++tugTick==192)
    {
        if (tugPhrase==15)
        {
            char rating[]="       PERFECT BEATS 00";
            rating[21]+=tugPerfect/10;
            rating[22]+=tugPerfect%10;
            phase=TUG_WIN;
            markClear();
            gpLine(22,"     THANKS FOR THINKING");
            gpLine(23,"        THEY ARE COOL");
            gpLine(24,"");
            gpLine(25,rating);
            gpLine(26,replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
            return;
        }
        ++tugPhrase;
        tugTick=0;
        tugDemo();
    }
    if (tugTick==84)
    {
        gpLine(22,"   YOUR TURN! HIT THE BOX");
        gpLine(24,"          GET READY!");
    }
    if (tugIndex>=8 || tugTick<84) return;
    delta=(s16)tugTick-98-(s16)tugIndex*12;
    if (delta>5 || input)
    {
        tugGrade(tugChart[tugPhrase][tugIndex],delta,input);
        if (tugMiss>TUG_TOTAL-TUG_GOAL)
        {
            phase=TUG_LOSS;
            spcStop();
            gpLine(22," CUT! THESE ARE SERIOUS SHIRTS");
            gpLine(24,"    HIT 54 OF 68 TO QUALIFY");
            gpLine(26,"START  /  RETRY   SELECT MENU");
        }
    }
}

static void drawTug(void)
{
    static const u16 poses[]={0,8,128,136,384,392};
    u8 side=0,center=tugPose,i,slot=12,t=tugTick,y=66;
    if (t>=96) t-=96;
    if (!tugLead && t%12<10) side=tugChart[tugPhrase][t/12];
    if (!tugLead)
    {
        u8 beat=t%24;
        if (beat<3 || beat>=22) y-=2;
        else if (beat<6 || beat>=19) --y;
        if (side==REACH && beat<8) y-=2;
    }
    if (phase==TUG_WIN) side=center=REACH;
    if (phase==TUG_LOSS) { side=0; center=FLUB; }
    oamSet(0,12,y,3,0,0,poses[side],3);
    oamSet(4,96,y,3,0,0,poses[center],4);
    oamSet(8,180,y,3,0,0,poses[side],5);
    if (phase==TUG_PLAY && !tugLead)
    {
        for (i=tugIndex;i<8;++i)
        {
            s16 x=232+(s16)i*24-(s16)tugTick*2;
            u8 move=tugChart[tugPhrase][i];
            if (x>255) break;
            if (!move) continue;
            oamSet(slot,x,156,3,0,0,352+(move-1)*2,7);
            slot+=4;
        }
    }
    for (;slot<=40;slot+=4) oamSetVisible(slot,OBJ_HIDE);
}

// Six guests share a fixed ballroom. Matching suits start on opposite sides.
enum { WIG_HUNT, WIG_PLUCK, WIG_LATE, WIG_BREAK, WIG_WRONG, WIG_TIMEOUT, NO_GUEST=6 };
static const u16 wigLimit[]={270,240,225,225};
static u16 wigPoints;
static const u8 wigPeek[]={45,38,32,32};
static const u8 wigSeconds[]={16,19,21,24};
static const char *wigLines[]={
    "  THAT CHIMP TOOK MY HAIR!", "  PERFECTLY NATURAL HAIR LOSS!",
    "   500 WIGS? NO THANK YOU!", "     I'M FINALLY ME!"
};
static u8 wigParty,wigCount,wigMiss,wigMode,wigTarget,wigChosen,wigNear;
static u16 wigTick;
static u8 wigY,wigLeft,wigWalk,wigArm,wigHint,wigFlash,wigClock,wigSecs,wigSub;
static s16 wigX,guestX[NO_GUEST];
static u8 guestY[NO_GUEST],guestLeft[NO_GUEST],guestUp[NO_GUEST];

static void wigHUD(void)
{
    char s[]="P1/4  WIG 0/4  MISS 0/3  00S";
    s[1]+=wigParty;
    s[10]+=wigCount;
    s[12]+=wigParty;
    s[20]+=wigMiss;
    s[25]+=wigSecs/10;
    s[26]+=wigSecs%10;
    gpLine(1,s);
}

static void wigOrder(void)
{
    u8 i;
    s16 best=-1;
    wigMode=WIG_HUNT;
    // Prefer someone across the screen who is about to walk away.
    for (i=0;i<NO_GUEST;++i)
    {
        s16 score=distance(wigX,guestX[i]);
        if (i==wigChosen) continue;
        if (guestLeft[i] && guestX[i]<wigX) score+=44;
        if (!guestLeft[i] && guestX[i]>wigX) score+=44;
        if (score>best) { best=score; wigTarget=i; }
    }
    wigTick=wigArm=wigFlash=wigWalk=0;
    wigChosen=wigNear=NO_GUEST;
    gpLine(2,"[============================]");
    gpLine(24,"   WATCH FOR A TILTED WIG...");
    gpLine(26,wigHint ? " A GRAB   B ROAR TO REVEAL" : " A GRAB    AVOID REAL HAIR!");
}

static void beginWilson(u8 party)
{
    static const u8 startX[]={70,178,32,210,110,156};
    static const u8 startY[]={150,112,114,148,178,170};
    u8 i;
    setScreenOff();
    if (phase==MENU)
    {
        dmaCopyVram(&wig_tiles,DOOR_TILES,&wig_tiles_end-&wig_tiles);
        dmaCopyVram(&wig_objs,0x2000,8192);
        dmaCopyVram(&wig_extra,0x3800,4096);
        dmaCopyVram(&wig_lock,0x37f0,32);
        dmaCopyCGram(&wig_paint,176,160);
        bgSetGfxPtr(1,DOOR_TILES);
        bgSetMapPtr(1,ROOM_MAP,SC_32x32);
    }
    // Alternate the cocktail bar and the cake without scrolling.
    dmaCopyVram(&wig_map+((party&1)<<11),ROOM_MAP,2048);
    dmaCopyCGram(&wig_colors+(u16)(party==3 ? 0 : party)*96,64,96);
    oamSetEx(0,OBJ_SMALL,OBJ_HIDE);
    for (i=4;i<=100;i+=4) oamSetEx(i,OBJ_LARGE,OBJ_HIDE);
    for (i=0;i<NO_GUEST;++i)
    {
        guestX[i]=party==3 ? 256-startX[i] : startX[i];
        guestLeft[i]=(i==1 || i==2 || i==5) ^ (party==3);
        guestY[i]=startY[i];
        guestUp[i]=(i+party)&1;
    }
    phase=WIG_PLAY;
    if (!party) wigPoints=0;
    wigParty=party;
    wigCount=wigMiss=wigClock=wigLeft=wigWalk=0;
    wigSecs=wigSeconds[party];
    wigSub=snes_fps;
    wigX=128;
    bgSetScroll(1,0,0);
    wigY=148;
    wigHint=1;
    wigChosen=NO_GUEST;
    gpLine(22,"");
    wigHUD();
    wigOrder();
    setScreenOn();
}

static void wigLoss(void)
{
    phase=WIG_LOSS;
    spcPlaySound(SFX_REALHAIR);
    gpLine(2,"       CONTRACT CANCELLED");
    if (wigMode==WIG_TIMEOUT) gpLine(24,"  TIME UP! THE PARTY IS OVER.");
    else gpLine(24,wigMode==WIG_WRONG ? "    THAT'S MY REAL HAIR!" : " THREE CLIENTS STILL IN WIGS!");
    gpLine(26,"START RETRY PARTY   SELECT OUT");
}

static void wigWalkGuests(void)
{
    u8 i,step=1;
    if ((wigClock&3)<wigParty) ++step;
    for (i=0;i<NO_GUEST;++i)
    {
        if (guestLeft[i]) guestX[i]-=step;
        else guestX[i]+=step;
        if (guestX[i]<=24) guestLeft[i]=0;
        if (guestX[i]>=232) guestLeft[i]=1;
        if ((wigClock+i)&1) continue;
        if (guestY[i]<=112) guestUp[i]=0;
        if (guestY[i]>=182) guestUp[i]=1;
        if (guestUp[i]) --guestY[i];
        else ++guestY[i];
    }
}

static void wigHunt(u16 held,u16 pressed)
{
    u8 i;
    s16 best=100;
    if (wigTick<wigPeek[wigParty]) return;
    wigWalkGuests();
    if (wigArm) --wigArm;
    if (wigFlash) --wigFlash;
    // The crowd gets a brief head start after the wig drops.
    if (wigTick<60)
    {
        if (wigTick==wigPeek[wigParty]) gpLine(24,"    TRACK HIM! GET READY...");
        return;
    }
    // Spend party time only while the player can move and grab.
    if (!--wigSub)
    {
        wigSub=snes_fps;
        --wigSecs;
        wigHUD();
        if (!wigSecs) { wigMode=WIG_TIMEOUT; wigLoss(); return; }
        if (wigSecs<=3) spcPlaySound(SFX_MENU);
    }
    wigWalk=held&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN) ? 1 : 0;
    if ((held&KEY_LEFT) && wigX>28) { wigX-=3; wigLeft=1; }
    if ((held&KEY_RIGHT) && wigX<228) { wigX+=3; wigLeft=0; }
    if ((held&KEY_UP) && wigY>112) wigY-=3;
    if ((held&KEY_DOWN) && wigY<184) wigY+=3;
    if ((pressed&KEY_B) && wigHint)
    {
        wigHint=0;
        wigFlash=48;
        spcPlaySound(SFX_CHESTBEAT);
        gpLine(26," ROAR USED!     A: GRAB");
    }
    // Use the guest marked on the previous frame to resolve close crossings.
    if ((pressed&KEY_A) && !wigArm)
    {
        if (wigNear==NO_GUEST) wigArm=14;
        else
        {
            wigChosen=wigNear;
            // Make the reach animation face outwards near either wall.
            wigLeft=guestX[wigNear]<62 || (guestX[wigNear]<=194 && guestX[wigNear]<wigX);
            wigWalk=0;
            if (wigNear!=wigTarget)
            {
                wigMode=WIG_WRONG;
                wigLoss();
                return;
            }
            wigMode=WIG_PLUCK;
            wigTick=0;
            ++wigCount;
            wigHUD();
            spcPlaySound(SFX_PLUCKWIG);
            gpLine(2,"");
            gpLine(24,wigLines[(wigCount-1)&3]);
            gpLine(26,"");
            return;
        }
    }
    wigNear=NO_GUEST;
    for (i=0;i<NO_GUEST;++i)
    {
        s16 dx=distance(wigX,guestX[i]),dy=distance(wigY,guestY[i]);
        if (dy<=12 && dx<=34 && dx+dy*2<best)
        {
            best=dx+dy*2;
            wigNear=i;
        }
    }
    if (wigTick>=wigLimit[wigParty])
    {
        wigMode=WIG_LATE;
        wigChosen=wigTarget;
        wigTick=wigWalk=wigArm=0;
        ++wigMiss;
        wigHUD();
        if (wigMiss==3) { wigLoss(); return; }
        spcPlaySound(SFX_BRAKE);
        gpLine(24,"   TOO SLOW! NEXT CLIENT...");
        return;
    }
    if (!(wigTick&3))
    {
        char bar[]="[............................]";
        u8 fill=28-((u16)(wigTick-60)*28)/(wigLimit[wigParty]-60);
        for (i=1;i<=fill;++i) bar[i]='=';
        gpLine(2,bar);
        if (wigArm) gpLine(24,"      MISSED! MOVE CLOSER.");
        else if (wigNear!=NO_GUEST) gpLine(24,"   A GRABS THE MARKED GUEST");
        else gpLine(24,"    GO! CATCH YOUR CLIENT.");
    }
}

static void updateWilson(u16 held,u16 pressed)
{
    if (phase!=WIG_PLAY)
    {
        if (phase==WIG_LOSS && (pressed&KEY_START)) beginWilson(wigParty);
        return;
    }
    ++wigClock;
    ++wigTick;
    if (wigMode==WIG_BREAK)
    {
        if (wigTick==90) beginWilson(wigParty+1);
        return;
    }
    if (wigMode!=WIG_HUNT)
    {
        if (wigTick<48) return;
        if (wigCount==4+wigParty)
        {
            wigMode=WIG_BREAK;
            wigTick=0;
            wigPoints+=2000+wigSecs*100+(2-wigMiss)*250+wigHint*200;
            if (wigParty==3)
            {
                phase=WIG_WIN;
                markClear();
                gpLine(2,"      ALL 22 CLIENTS BALD!");
                gpLine(24,"  YOU'RE THE LIFE OF THE PARTY");
                gpLine(26,replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
            }
            else
            {
                spcPlaySound(SFX_CHESTBEAT);
                gpLine(24,"   PARTY CLEAR! NEXT BOOKING");
                gpLine(26,wigParty==2 ? "  MIRROR BALL! SEVEN CLIENTS" : "  FASTER GUESTS. QUICKER WIGS.");
            }
        }
        else wigOrder();
        return;
    }
    wigHunt(held,pressed);
}

static void drawWilson(void)
{
    u8 i,tile=0,y=wigY,flip=wigLeft;
    s16 x=wigX;
    u8 reveal=wigMode==WIG_HUNT && (wigTick<wigPeek[wigParty] || wigFlash);
    if (wigWalk && (wigClock&8)) tile=8;
    if (wigArm || wigMode==WIG_WRONG) tile=128;
    if (wigMode==WIG_PLUCK) tile=wigTick<12 ? 128 : 136;
    if (wigMode==WIG_BREAK) { tile=136; y-=(frame>>2)&3; }
    if (wigMode==WIG_PLUCK || wigMode==WIG_WRONG)
    {
        x=guestX[wigChosen]+(flip ? 30 : -30);
        y=guestY[wigChosen];
        if (wigMode==WIG_WRONG) x+=(frame>>2)&1;
    }
    if (wigNear!=NO_GUEST && wigMode==WIG_HUNT && !wigArm)
        oamSet(0,guestX[wigNear]-4,guestY[wigNear],3,0,0,383,3);
    else oamSetVisible(0,OBJ_HIDE);
    for (i=0;i<NO_GUEST;++i)
    {
        s16 gx=guestX[i];
        u16 t=384;
        u8 gy=guestY[i]-32;
        u8 slot=4+i*4;
        // The tilt must be visible even at an exact crossing. Swap the
        // client's OAM slot with the first guest only during the reveal.
        if (reveal)
        {
            if (i==wigTarget) slot=4;
            else if (!i) slot=4+wigTarget*4;
        }
        if (reveal && i==wigTarget) t=392;
        else if (wigMode==WIG_HUNT && wigTick>=wigPeek[wigParty] && ((wigClock+i*3)&8)) t=388;
        if (i==wigChosen && wigMode!=WIG_LATE)
        {
            t=wigMode==WIG_WRONG ? 448 : 396;
            if (wigMode==WIG_PLUCK && wigTick>16)
                gx+=guestLeft[i] ? -(wigTick-16)*4 : (wigTick-16)*4;
        }
        if (guestY[i]+14<y && t!=392)
        {
            oamSetVisible(slot,OBJ_HIDE);
            slot+=60;
        }
        else oamSetVisible(slot+60,OBJ_HIDE);
        if (gx< -16 || gx>271) oamSetVisible(slot,OBJ_HIDE);
        else oamSet(slot,gx-16,gy,3,guestLeft[i],0,t,4+i%3);
    }
    oamSet(44,x-32,y-64,3,flip,0,tile+flip*4,3);
    oamSet(48,x,y-64,3,flip,0,tile+4-flip*4,3);
    oamSet(52,x-32,y-32,3,flip,0,tile+64+flip*4,3);
    oamSet(56,x,y-32,3,flip,0,tile+68-flip*4,3);
    if (wigMode==WIG_PLUCK && wigTick<12)
        oamSet(60,guestX[wigChosen]-16+(flip ? 2 : -2)*wigTick,y-48-2*wigTick,3,0,0,452,7);
    else if (wigMode==WIG_WRONG)
        oamSet(60,guestX[wigChosen]-16,y-58-((frame>>2)&3),3,0,0,456,7);
    else if (wigMode==WIG_BREAK)
        oamSet(60,x+16,y-70,3,0,0,460,7);
    else oamSetVisible(60,OBJ_HIDE);
}

// Pink Bag. Distances are the points on the route where the prank crosses
// Dad's feet. Rolling and flying projectiles close faster than the pavement.
enum { CUSHION, MEATBALL, SHOES, BATTER, PHOTO_TIME=42, HOME_STEPS=8960, PINK_HOP=32 };
struct Prank { s16 at; u8 prop; };
static const struct Prank pranks[]={
    {280,CUSHION},{548,CUSHION},{802,BATTER},{1080,MEATBALL},
    {1330,SHOES},{1560,BATTER},{1770,CUSHION},{1980,MEATBALL},{2180,BATTER},
    {2490,SHOES},{2690,MEATBALL},{2880,BATTER},{3060,CUSHION},{3096,CUSHION},
    {3280,SHOES},{3460,BATTER},{3600,MEATBALL},{3790,SHOES},{3970,BATTER},
    {4110,BATTER},{4280,CUSHION},{4430,MEATBALL},
    {4770,CUSHION},{4806,CUSHION},{4950,BATTER},{5110,MEATBALL},
    {5280,SHOES},{5450,BATTER},{5570,BATTER},{5720,CUSHION},
    {5870,MEATBALL},{6030,BATTER},{6190,SHOES},
    {6592,BATTER},{6742,SHOES},{6912,CUSHION},{6948,CUSHION},{7112,BATTER},
    {7242,MEATBALL},{7402,SHOES},{7562,BATTER},{7682,BATTER},{7822,CUSHION},
    {7972,MEATBALL},{8132,BATTER},{8262,SHOES},{8432,CUSHION},{8468,CUSHION},
    {8622,BATTER},{8752,MEATBALL},{0,0}
};
static const char *pinkHints[]={
    " PINK BAG!       B TO JUMP"," MEATBALL!       B TO JUMP",
    " PUDDING SHOES!  B TO JUMP"," CAKE BATTER! DOWN TO SLIDE"
};
static const char *pinkOuch[]={
    " WHAT'S THE JOKE, JANE?", " THAT'S A MEDICAL EMERGENCY!",
    " I THINK I'M MIGHTY SICK!", " JANE! THAT'S MY GOOD TIE!"
};
static s16 pinkRoad;
static u8 pinkArea,pinkNext,pinkSecs,pinkClock,pinkHits,pinkHurt,pinkJump,pinkAir;
static u8 pinkSlide,pinkRun,pinkStarted,pinkHint,pinkPose,pinkLast;

static void pinkPan(void)
{
    static const u16 maps[]={COURSE_MAP,ROOM_MAP,MENU_MAP,BEDROOM_MAP};
    dmaMemory table;
    bgSetMapPtr(1,maps[pinkArea],SC_64x32);
    table.mem.p=&pink_scroll+(pinkRoad&2047)*10;
    REG_A1T6LH=table.mem.c.addr;
    REG_A1B6=table.mem.c.bank;
}

static void pinkHUD(void)
{
    char s[]="PHOTO 00S   RED 0/3   ROAD 1/4";
    char route[]="|............................|";
    s[6]+=pinkSecs/10;
    s[7]+=pinkSecs%10;
    s[16]+=pinkHits;
    s[27]+=pinkArea;
    route[1+pinkRoad/320]='>';
    gpLine(1,s);
    gpLine(2,route);
}

static void beginPink(void)
{
    u8 i;
    setScreenOff();
    if (phase==MENU)
    {
        dmaCopyVram(&pink_tiles,DOOR_TILES,&pink_tiles_end-&pink_tiles);
        dmaCopyVram(&pink_maps,COURSE_MAP,4096);
        dmaCopyVram(&pink_maps+4096,ROOM_MAP,4096);
        dmaCopyVram(&pink_maps+8192,BEDROOM_MAP,4096);
        dmaCopyVram(&pink_maps+12288,MENU_MAP,4096);
        dmaCopyVram(&pink_objs,0x2000,8192);
        dmaCopyVram(&pink_family,0x3800,4096);
        dmaCopyCGram(&pink_colors,64,96);
        bgSetGfxPtr(1,DOOR_TILES);
    }
    dmaCopyCGram(&pink_paint,176,160);
    for (i=0;i<=64;i+=4) oamSetEx(i,OBJ_LARGE,OBJ_HIDE);
    pinkArea=pinkRoad=pinkNext=pinkHits=pinkHurt=pinkJump=pinkAir=0;
    pinkSlide=pinkRun=pinkStarted=pinkPose=0;
    pinkSecs=PHOTO_TIME;
    pinkClock=snes_fps;
    pinkHint=255;
    phase=PINK_PLAY;
    bgSetScroll(1,0,0);
    REG_DMAP6=2;
    REG_BBAD6=0x0f;
    pinkPan();
    pinkHUD();
    gpLine(22,"");
    gpLine(24,"HOLD RIGHT TO LEAVE THE OFFICE");
    gpLine(26," B JUMP   DOWN SLIDE   3 HITS!");
    setScreenOn();
    WaitForVBlank();
    REG_HDMAEN=HDMA_CHANNEL6;
}

static void pinkLoss(void)
{
    phase=PINK_LOSS;
    spcPlaySound(SFX_RASPBERRY);
    gpLine(24,pinkSecs ? " TOO RED FOR THE FAMILY PHOTO!" : " THEY TOOK IT WITHOUT YOU!");
    gpLine(26," START RETRY    SELECT MENU");
}

static s16 pinkGap(const struct Prank *p)
{
    s16 gap=p->at-pinkRoad;
    if (p->prop==MEATBALL || p->prop==BATTER) gap+=gap>>2;
    return gap;
}

static void updatePink(u16 held,u16 pressed)
{
    const struct Prank *p;
    u8 hint;
    s16 gap;
    if (phase!=PINK_PLAY)
    {
        if (phase==PINK_LOSS && (pressed&KEY_START)) beginPink();
        return;
    }
    if (pinkPose)
    {
        ++pinkPose;
        if (pinkPose==32) spcPlaySound(SFX_SHUTTER);
        if (pinkPose==66)
        {
            phase=PINK_WIN;
            markClear();
            gpLine(24," FAMILY PHOTO SAVED. NICE TRY!");
            gpLine(26,replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
        }
        return;
    }
    if (!pinkStarted)
    {
        if (!(held&KEY_RIGHT)) return;
        pinkStarted=1;
        spcPlaySound(SFX_RASPBERRY);
    }
    if (!--pinkClock)
    {
        pinkClock=snes_fps;
        --pinkSecs;
        pinkHUD();
        if (!pinkSecs) { pinkLoss();return; }
        if (pinkSecs<=5) spcPlaySound(SFX_MENU);
    }
    if (pinkHurt)
    {
        --pinkHurt;
        return;
    }
    if (!pinkJump && (pressed&KEY_B))
    {
        pinkJump=PINK_HOP;
        spcPlaySound(SFX_JUMP);
    }
    if (pinkJump) --pinkJump;
    // Preserve the jump's reach at four pixels per frame so Dad can land
    // between paired cushions and the following slide.
    pinkAir=pinkJump*(PINK_HOP-pinkJump)/6;
    pinkSlide=!pinkJump && (held&KEY_DOWN);
    pinkRun=(held&KEY_RIGHT) || pinkSlide;
    if (pinkRun) pinkRoad+=pinkSlide ? 3 : 4;
    if (pinkRoad>=HOME_STEPS)
    {
        pinkRoad=HOME_STEPS;
        pinkPose=1;
        pinkHUD();
        gpLine(24,"     EVERYBODY SAY CHEESE!");
        gpLine(26,"");
        return;
    }
    if ((!pinkArea && pinkRoad>=2304) || (pinkArea==1 && pinkRoad>=4608) || (pinkArea==2 && pinkRoad>=6400))
    {
        ++pinkArea;
        pinkHUD();
        spcPlaySound(SFX_MENU);
    }
    p=&pranks[pinkNext];
    if (p->at && p->at+22<pinkRoad) { ++pinkNext; ++p; }
    gap=pinkGap(p);
    if (p->at && gap>=-16 && gap<=16)
    {
        if (p->prop==BATTER ? !pinkSlide : pinkAir<(p->prop==MEATBALL ? 25 : 17))
        {
            ++pinkHits;
            pinkLast=p->prop;
            ++pinkNext;
            pinkJump=pinkAir=pinkSlide=0;
            pinkHurt=48;
            pinkHint=255;
            pinkHUD();
            if (pinkHits==3) { pinkLoss();return; }
            spcPlaySound(SFX_RASPBERRY);
            gpLine(24,pinkOuch[pinkLast]);
            return;
        }
    }
    hint=4+pinkArea;
    if (p->at && gap<=215) hint=p->prop;
    if (pinkHint!=hint)
    {
        pinkHint=hint;
        if (hint<4)
        {
            gpLine(24,pinkHints[hint]);
            if (hint==BATTER) spcPlaySound(SFX_WHOOSH);
        }
        else if (!p->at) gpLine(24,"    ALMOST HOME! KEEP RUNNING!");
        else if (!pinkArea) gpLine(24,"   1 / OUT OF THE OFFICE");
        else if (pinkArea==1) gpLine(24,"   2 / AVOID THE HOSPITAL");
        else if (pinkArea==2) gpLine(24,"   3 / CUT THROUGH THE PARK");
        else gpLine(24,"   4 / RACE DOWN YOUR STREET");
    }
}

static void drawPink(void)
{
    const struct Prank *p=&pranks[pinkNext];
    u8 slot=4,tile=0;
    s16 x=56,remaining=HOME_STEPS-pinkRoad;
    if (pinkPose)
    {
        x+=pinkPose<20 ? pinkPose*2 : 40;
        tile=pinkPose<20 ? ((pinkPose>>2)&3)*4 : 76;
    }
    else if (pinkHurt) tile=72;
    else if (pinkJump) tile=64;
    else if (pinkSlide) tile=68;
    else if (pinkRun) tile=((pinkRoad>>3)&3)*4;
    oamSet(0,x-16,144-pinkAir,3,0,0,tile,3);
    while (p->at && slot<20)
    {
        s16 gap=pinkGap(p);
        u8 y=144,flip=0;
        if (gap>215) break;
        if (p->prop==BATTER) y=130;
        if (p->prop==MEATBALL)
        {
            y-=(pinkRoad>>2)&3;
            flip=(pinkRoad>>3)&1;
        }
        oamSet(slot,40+gap,y,3,flip,0,128+4*p->prop,4);
        slot+=4;
        ++p;
    }
    if (pinkHurt)
        oamSet(20,36+(frame&3),118,3,0,0,196,5);
    else oamSetVisible(20,OBJ_HIDE);
    if (pinkHint<4 && !pinkHurt && !pinkPose)
    {
        oamSet(24,214,38,3,0,0,192,5);
        if (pinkHint==BATTER) oamSet(28,214,73,3,0,0,200,5);
        else oamSetVisible(28,OBJ_HIDE);
    }
    else
    {
        oamSetVisible(24,OBJ_HIDE);
        oamSetVisible(28,OBJ_HIDE);
    }
    for (;slot<20;slot+=4) oamSetVisible(slot,OBJ_HIDE);
    if (remaining<144)
    {
        oamSet(32,105+remaining,144,3,0,0,392,7);
        oamSet(36,137+remaining,144,3,0,0,396,7);
        oamSet(40,173+remaining,144,3,0,0,384,6);
    }
    else for (slot=32;slot<=40;slot+=4) oamSetVisible(slot,OBJ_HIDE);
    if (pinkPose>=32 && pinkPose<43) oamSet(64,167,132,3,0,0,204,5);
    else oamSetVisible(64,OBJ_HIDE);
}

// A Christmas Carol. Positions are screen-space centres, with the pavement at 176.
enum { RUNNER=1, CRAWLER, GUNNER, MAMA, EGG, CAROL_FOES=4, CAROL_SHOTS=8 };
struct Bonie { s16 x,y; u8 kind,hp,age; };
struct Bolt { s16 x,y,dy; u8 weapon; };
static struct Bonie brigade[CAROL_FOES];
static struct Bolt bolts[CAROL_SHOTS],embers[3];
static s16 carolRoad,carolX,carolY,cane,lootX,blastX,blastY,bossX;
static u16 carolTick,carolPoints,carolBank;
static u8 carolStage,carolGuns,gun,armor,cheer,stun,leap,reload,invincible;
static u8 loot,blast,bossHP,bossClock,aim,carolHint,carolDirty,carolStep,weaponSave,guardRight;
static const char *gunNames[]={"CANNON","SPREAD","LASER "};
static const char *fronts[]={"1 / LONDON   RIGHT TO ADVANCE","2 / WAY FUTURE   WATCH THE SKY","3 / BONE GATES   DOUBLE WAVES","4 / SKELETREX   JUMP THE FIRE"};
static void carolMessage(const char *s)
{
    gpLine(24,s);
    carolHint=110;
}
static void carolHUD(void)
{
    char bar[]="HP 0   CANNON    CHEER 0/5";
    char track[]="|............................|";
    u8 i;
    bar[3]+=armor;
    for (i=0;i<6;++i) bar[7+i]=gunNames[gun][i];
    bar[23]+=cheer;
    gpLine(1,bar);
    if (carolStage==3)
    {
        for (i=0;i<bossHP;++i) track[i+1]='=';
    }
    else track[1+carolRoad/(carolStage ? 160 : 128)]='>';
    gpLine(2,track);
    carolDirty=0;
}
static void beginCarol(u8 stage)
{
    u8 i;
    setScreenOff();
    if (phase==MENU)
    {
        dmaCopyVram(&carol_tiles,DOOR_TILES,&carol_tiles_end-&carol_tiles);
        dmaCopyVram(&carol_objs,0x2000,8192);
        dmaCopyVram(&carol_extra,0x3800,4096);
        dmaCopyCGram(&carol_colors,64,96);
        dmaCopyCGram(&carol_paint,176,160);
        bgSetGfxPtr(1,DOOR_TILES);
    }
    dmaCopyVram(&carol_maps+((u16)(stage==3 ? 2 : stage)<<12),COURSE_MAP,4096);
    bgSetMapPtr(1,COURSE_MAP,SC_64x32);
    bgSetScroll(1,0,0);
    for (i=0;i<=100;i+=4) oamSetEx(i,i<48 ? OBJ_LARGE : OBJ_SMALL,OBJ_HIDE);
    for (i=0;i<CAROL_FOES;++i) brigade[i].hp=0;
    for (i=0;i<CAROL_SHOTS;++i) bolts[i].x=0;
    for (i=0;i<3;++i) embers[i].x=0;
    if (phase==CAROL_LOSS)
    {
        carolGuns=weaponSave;
        carolPoints=carolBank;
    }
    else
    {
        if (stage) carolPoints+=500+armor*250;
        else carolPoints=0;
        carolBank=carolPoints;
        weaponSave=carolGuns;
    }
    gun=carolGuns&4 ? 2 : carolGuns&2 ? 1 : 0;
    guardRight=stage==3;
    carolStage=stage;
    carolRoad=carolStep=carolTick=leap=aim=reload=stun=loot=blast=invincible=0;
    carolX=42; carolY=160; cane=0;
    armor=5; cheer=stage==3 ? 5 : 0;
    bossX=214; bossHP=28; bossClock=0;
    phase=CAROL_PLAY;
    carolHUD();
    gpLine(22,"");
    carolMessage(fronts[stage]);
    gpLine(26,"Y FIRE  B JUMP  X GUN  A CHEER");
    setScreenOn();
}
static void carolHit(void)
{
    if (invincible || cane) return;
    invincible=72;
    --armor;
    carolDirty=1;
    spcPlaySound(SFX_HIT);
    if (!armor)
    {
        phase=CAROL_LOSS;
        gpLine(24," CRAP DANG IT, THIS SUCKS!");
        gpLine(26," START / RETRY THIS STAGE");
    }
}
static void spawnBone(u8 kind,s16 x)
{
    static const u8 health[]={0,2,1,3,6,1};
    u8 i;
    struct Bonie *b=brigade;
    for (i=0;i<CAROL_FOES;++i,++b)
    {
        if (b->hp) continue;
        b->kind=kind; b->hp=health[kind]; b->age=0;
        b->x=x; b->y=kind==GUNNER ? 118 : 160;
        return;
    }
}
static void fireBone(s16 x,s16 y,s16 dy)
{
    u8 i;
    for (i=0;i<3;++i) if (!embers[i].x)
    {
        embers[i].x=x; embers[i].y=y; embers[i].dy=dy;
        break;
    }
}
static void burstAt(s16 x,s16 y)
{
    blastX=x; blastY=y; blast=12;
    spcPlaySound(SFX_BONES);
}
static void carolWaves(void)
{
    // Each row covers eight spawn points. Mix shorter gaps into the later streets.
    static const u8 waves[]={
        1,1,2,1,1,2,1,3, 1,2,1,3,2,4,1,2, 3,1,2,4,3,2,1,4, 2,3,4,2,
        3,2,1,4,2,3,1,2, 4,3,2,1,3,4,2,3, 2,4,3,1,2,3,4,1, 3,2,4,3,2,1,4,3,
        4,2,3,1,2,4,1,3, 1,3,2,1,4,3,2,4, 3,4,2,3,1,4,3,2, 4,3,4,1,3,2,3,4
    };
    u8 n=carolStep;
    if (carolRoad>=((u16)n<<7)+40)
    {
        ++carolStep;
        carolDirty=1;
        if (n<(carolStage ? 32 : 25))
        {
            u8 kind=waves[n+(carolStage==2 ? 60 : carolStage ? 28 : 0)];
            spawnBone(kind,266);
            if (carolStage==2 && !(n&1)) spawnBone(RUNNER,324);
            if (kind==GUNNER && !carolHint) carolMessage(" FLYER! JUMP AND SHOOT");
            if (carolStage && (n&3)==2) spawnBone(CRAWLER,310);
        }
        if (n==2 || n==10 || n==18 || n==26)
        {
            loot=(n&8) ? 2 : 1;
            lootX=254;
            carolMessage(loot==1 ? " GOLD DROP / GRAB SPREAD" : " GRAB THE PIERCING LASER");
        }
    }
}
static void carolBoss(void)
{
    u8 cycle=bossHP>18 ? 96 : bossHP>9 ? 86 : 76;
    if (++bossClock>=cycle) bossClock=0;
    if (bossClock==1)
    {
        fireBone(bossX-29,163,0);
        spcPlaySound(SFX_QUAKE);
    }
    if (bossHP<=18 && bossClock==42) fireBone(bossX-29,106,0);
    if (bossHP<=9 && bossClock==55) spawnBone(RUNNER,bossX-18);
    if (bossX<210 && bossClock<40) ++bossX;
    if (bossClock>cycle-21 && bossX>175) bossX-=2;
    if (carolX>bossX-38) carolHit();
    if (cane && cane>=bossX-24)
    {
        burstAt(bossX-16,148);
        if (bossHP>2) bossHP-=2;
        else bossHP=1;
        carolDirty=1;
        cane=0;
    }
}
static void carolEnemies(void)
{
    u8 i;
    struct Bonie *b=brigade;
    struct Bolt *e=embers;
    for (i=0;i<3;++i,++e)
    {
        if (!e->x) continue;
        e->x-=carolStage ? 3 : 2;
        e->y+=e->dy;
        if (e->x<4 || e->y>178) e->x=0;
        else if (e->x>carolX-13 && e->x<carolX+13 && e->y>carolY-16 && e->y<carolY+16)
        {
            carolHit(); e->x=0;
        }
    }
    if (stun) { --stun; return; }
    for (i=0;i<CAROL_FOES;++i,++b)
    {
        if (!b->hp) continue;
        ++b->age;
        if (b->kind==EGG)
        {
            if (b->age==36) b->kind=CRAWLER;
        }
        else if (b->kind==GUNNER)
        {
            b->x-=2;
            if (b->age==(carolStage ? 23 : 48))
                fireBone(b->x-12,120,1);
        }
        else if (b->kind==MAMA)
        {
            b->x-=2;
            if (b->age==28 || b->age==60) spawnBone(EGG,b->x-24);
        }
        else b->x-=b->kind==CRAWLER ? 4 : 3;
        if (b->x<-16) { b->hp=0; continue; }
        if (b->x>carolX-20 && b->x<carolX+20 && b->y>carolY-26 && b->y<carolY+24)
            carolHit();
        if (cane && b->x<cane+24 && b->x>cane-24)
        {
            if (carolStage<3) carolPoints+=100;
            b->hp=0;
            burstAt(b->x,b->y);
        }
    }
}
static void carolShoot(void)
{
    u8 i,count=0;
    struct Bolt *s=bolts;
    for (i=0;i<CAROL_SHOTS;++i,++s) if (!s->x)
    {
        s->weapon=gun; s->x=carolX+14; s->y=carolY+(aim==2 ? 9 : aim==1 ? -10 : 0);
        s->dy=aim==1 ? -3 : 0;
        if (count==1) s->dy-=2;
        if (count==2) s->dy+=2;
        if (!gun || gun==2 || ++count==3) break;
    }
    reload=gun==1 ? 14 : gun==2 ? 12 : 10;
    spcPlaySound(SFX_ZAP);
}
static void carolShots(void)
{
    u8 i,j;
    struct Bolt *s=bolts;
    for (i=0;i<CAROL_SHOTS;++i,++s)
    {
        struct Bonie *b=brigade;
        if (!s->x) continue;
        s->x+=s->weapon==2 ? 9 : 6;
        s->y+=s->dy;
        if (s->x>(carolStage==3 ? 255 : 196) || s->y<35 || s->y>175) { s->x=0; continue; }
        if (carolStage==3 && s->x>=bossX-24 && s->x<bossX+24)
        {
            // Break legs, rib cage, then skull. Only the glowing band is vulnerable.
            s16 target=bossHP>18 ? 163 : bossHP>9 ? 142 : 123;
            if (s->y>=target-11 && s->y<=target+11)
            {
                --bossHP; carolDirty=1;
                burstAt(s->x,s->y);
                if (bossHP==18) carolMessage(" RIBS EXPOSED! JUMP AND FIRE");
                if (bossHP==9) carolMessage(" FINISH HIM! AIM FOR THE HEAD");
                if (!bossHP) return;
            }
            s->x=0;
            continue;
        }
        for (j=0;j<CAROL_FOES;++j,++b)
        {
            if (!b->hp || s->x<b->x-11 || s->x>b->x+11) continue;
            if (s->y<b->y+((b->kind==CRAWLER || b->kind==EGG) ? 5 : -14) || s->y>b->y+15) continue;
            if (s->weapon==2 || --b->hp==0)
            {
                if (carolStage<3) carolPoints+=100;
                b->hp=0;
                burstAt(b->x,b->y);
                if (cheer<5 && ++cheer==5) carolMessage(" A / UNLEASH SCROOGE!");
                carolDirty=1;
                if (b->kind==MAMA && !loot) { loot=3; lootX=b->x; }
            }
            if (s->weapon!=2) s->x=0;
            break;
        }
    }
}
static void updateCarol(u16 held,u16 pressed)
{
    if (phase!=CAROL_PLAY)
    {
        if (phase==CAROL_LOSS && (pressed&KEY_START)) beginCarol(carolStage);
        return;
    }
    if (carolHint && !--carolHint)
        gpLine(24,carolStage==3 ? (bossHP>18 ? " SHOOT THE KNEES" : bossHP>9 ? " JUMP AND HIT THE RIBS" : " JUMP AND HIT THE SKULL") :
            " DOWN + Y LOW   UP + Y HIGH");
    ++carolTick;
    if (invincible) --invincible;
    if (blast) --blast;
    if (reload) --reload;
    if (cane)
    {
        cane+=4;
        if (cane>266) cane=0;
    }
    if ((pressed&KEY_A) && cheer==5)
    {
        cheer=0; carolDirty=1;
        cane=1;
        spcPlaySound(SFX_CHEER);
        carolMessage(" SCROOGE / MERRY CHRISTMAS!");
    }
    if (pressed&KEY_X)
    {
        do { if (++gun==3) gun=0; } while (!(carolGuns&(1<<gun)));
        carolDirty=1;
    }
    if ((pressed&KEY_B) && !leap) leap=42;
    if (leap) --leap;
    carolY=160-leap*(42-leap)/9;
    aim=held&(KEY_UP|KEY_R) ? 1 : held&(KEY_DOWN|KEY_L) ? 2 : 0;
    if ((held&KEY_LEFT) && carolX>17) carolX-=2;
    if (!(held&KEY_RIGHT)) guardRight=0;
    if ((held&KEY_RIGHT) && !guardRight)
    {
        if (carolX<(carolStage==3 ? 144 : 68)) carolX+=2;
        else if (carolStage!=3)
        {
            carolRoad+=2;
            if (carolRoad>=(carolStage ? 4480 : 3584))
            {
                beginCarol(carolStage+1);
                return;
            }
            carolWaves();
        }
    }
    if (loot)
    {
        lootX-=2;
        if (lootX<-12) loot=0;
        else if (lootX<carolX+22 && lootX>carolX-22 && carolY>=132)
        {
            if (loot==3)
            {
                stun=100;
                carolMessage(" GOOP! THE BONIES ARE LAUGHING");
            }
            else
            {
                gun=loot; carolGuns|=1<<gun;
                carolMessage(gun==1 ? " SPREAD SHOT! X TO SWITCH" : " LASER! CUT THROUGH THE HORDE");
            }
            loot=0; carolDirty=1;
            spcPlaySound(SFX_LOOT);
        }
    }
    if (carolStage==3) carolBoss();
    carolEnemies();
    if (phase==CAROL_LOSS) { carolHUD(); return; }
    if ((held&KEY_Y) && !reload) carolShoot();
    carolShots();
    if (carolDirty) carolHUD();
    if (!bossHP)
    {
        blast=0;
        spcPlaySound(SFX_WIN);
        phase=CAROL_WIN;
        markClear();
        gpLine(24," SCROOGE SAVED CHRISTMAS!");
        gpLine(26,replaying ? "START  /  LEVEL SELECT" : "START  /  NEXT LEVEL");
    }
}
static void drawCarol(void)
{
    u8 i,t,slot=48;
    s16 y;
    struct Bonie *b=brigade;
    // A 32px sprite at 240 wraps into the top 16px of the HUD.
    for (i=0;i<=100;i+=4) oamMemory[i+1]=224;
    t=aim==1 ? 68 : leap ? 64 : (padsCurrent(0)&(KEY_LEFT|KEY_RIGHT)) ? ((carolTick>>3)&3)*4 : 0;
    if (!(invincible&4)) oamSet(0,carolX-16,carolY-16,3,0,0,t,3);
    for (i=0;i<CAROL_FOES;++i,++b) if (b->hp && b->x<271)
    {
        t=b->kind==RUNNER ? 128+((carolTick>>1)&4) : b->kind==CRAWLER ? 136 :
            b->kind==GUNNER ? 140 : b->kind==MAMA ? 192 : 196;
        oamSet(4+i*4,b->x-16,b->y-16-(stun && (frame&4) ? 3 : 0),3,0,0,t,4);
    }
    if (loot) oamSet(20,lootX-16,140+((frame>>2)&3),3,0,0,loot==1 ? 200 : loot==2 ? 204 : 392,6);
    if (cane) oamSet(24,cane-16,144,3,0,0,72+(frame&4),7);
    if (blast) oamSet(28,blastX-16,blastY-16,3,frame&1,0,396,6);
    if (carolStage==3 && bossHP)
    {
        y=112-((bossClock>>3)&3);
        oamSet(32,bossX-32,y,3,0,0,384,5);
        oamSet(36,bossX,y,3,0,0,388,5);
        oamSet(40,bossX-32,y+32,3,0,0,448,5);
        oamSet(44,bossX,y+32,3,0,0,452,5);
        oamSet(100,bossX-35,bossHP>18 ? 159 : bossHP>9 ? 138 : 119,3,0,0,(frame&8) ? 462 : 463,6);
    }
    for (i=0;i<CAROL_SHOTS;++i) if (bolts[i].x)
    {
        oamSet(slot,bolts[i].x-4,bolts[i].y-4,3,0,0,bolts[i].weapon==2 ? 458 : bolts[i].weapon ? 459 : 456,6);
        slot+=4;
    }
    for (i=0;i<3;++i) if (embers[i].x)
    {
        oamSet(slot,embers[i].x-4,embers[i].y-4,3,0,0,457,6);
        slot+=4;
    }
    if (reload>=(gun==1 ? 13 : gun==2 ? 11 : 9)) oamSet(92,carolX+13,carolY-(aim==1 ? 17 : aim==2 ? -5 : 4),3,0,0,460,6);
    if (blast && blastX<239) oamSet(96,blastX+12-blast,blastY-30+blast,3,frame&1,0,461,6);
}

// Hot Dog Car. Each shop has a glass front, a loose suit and two traffic beats.
// Lanes are numbered from the sidewalk down. 3 means an empty stretch.
extern u8 dog_tiles,dog_tiles_end,dog_map,dog_colors,dog_sign,dog_objs,dog_paint;
struct Shop { u8 suit, fence, car; };
static const struct Shop shops[3][5]={
    {{1,1,3},{2,0,3},{1,1,2},{2,2,1},{1,0,1}},
    {{2,2,0},{1,0,2},{2,1,0},{1,1,0},{2,2,1}},
    {{1,1,0},{2,2,1},{2,0,2},{1,1,2},{2,2,0}}
};
enum { DOG_X=98, DOG_STORE=184, DOG_RACK=340, DOG_FENCE=478, DOG_CAR=610, DOG_SPAN=720 };
static u16 dogRoad,dogPan,dogScore,dogBank;
static u8 dogDistrict,dogShop,dogSuits,dogY,dogLead,dogStarted,dogArmed,dogGlass,dogGrab;
static u8 dogHit,dogSmoke,dogBits,dogTick,dogWait;
static u8 dogTrail[16],dogCopY,dogPursuit,dogBoost;
static const char *const dogNames[]={"1/3  SUIT ROW","2/3  THE OUTLETS","3/3  LAST CHANCE"};
static const char *const dogLoot[]={"WHO DID THIS?!","THAT COULD BE ANYBODY.","WHAT ABOUT DONALD?","JUST A RANDOM CAR.","WE ARE ALL LOOKING FOR HIM!"};

// Leave the streamed effect voice time to drain across loss and quick retry.
// The longest chase cue is the 240 ms siren (15 NTSC frames).
static u8 dogCueWait;
static void dogCue(u8 effect)
{
    if (dogCueWait) return;
    spcPlaySound(effect);
    dogCueWait=18;
}

static void dogHud(void)
{
    char row[]="SUITS 0/4   COP GAP [........]";
    char block[]="                      SHOP 1/5";
    u8 i;
    row[6]+=dogSuits;
    for (i=0;i<8;++i) if (dogLead>i*10) row[21+i]='#';
    block[27]+=dogShop;
    for (i=0;dogNames[dogDistrict][i];++i) block[i]=dogNames[dogDistrict][i];
    gpLine(2,block);
    gpLine(4,row);
}

static void dogNextShop(void)
{
    dogRoad=dogGlass=dogArmed=dogHit=dogGrab=dogBits=dogSmoke=0;
    dogHud();
    gpLine(22,"UP TO THE SUITS! A TO SMASH!");
}

static void dogStart(void)
{
    u8 i;
    setScreenOff();
    if (phase==MENU)
    {
        dmaCopyVram(&dog_tiles,DOOR_TILES,&dog_tiles_end-&dog_tiles);
        dmaCopyVram(&dog_map,ROOM_MAP,4096);
        dmaCopyVram(&dog_objs,0x2000,8192);
        dmaCopyVram(&dog_sign,0x3800,4096);
        dmaCopyCGram(&dog_paint,176,96);
        bgSetGfxPtr(1,DOOR_TILES);
        bgSetMapPtr(1,ROOM_MAP,SC_64x32);
        dogDistrict=dogBank=dogPan=dogCueWait=0;
    }
    dmaCopyCGram(&dog_colors+((u16)dogDistrict<<5),64,32);
    dmaCopyCGram(&dog_colors+((u16)dogDistrict<<5),224,32);
    for (i=0;i<=60;i+=4) oamSetEx(i,OBJ_LARGE,OBJ_HIDE);
    dogY=140;
    dogLead=40;
    dogCopY=dogY;
    dogPursuit=dogBoost=0;
    for (i=0;i<16;++i) dogTrail[i]=dogY;
    dogStarted=dogShop=dogSuits=dogTick=dogWait=0;
    dogScore=dogBank;
    phase=DOG_PLAY;
    dogNextShop();
    gpLine(24,"HOLD B TO DRIVE. GET 4 SUITS!");
    setScreenOn();
}

static void dogLose(void)
{
    phase=DOG_LOSS;
    dogCue(SFX_SIREN);
    gpLine(22,dogLead ? "NOT ENOUGH SUITS!" : "THEY FOUND THE GUY.");
    gpLine(24,"START TO RETRY THIS DISTRICT");
}

static void dogBump(u8 bit)
{
    if (dogHit&bit) return;
    dogHit|=bit;
    dogBoost=0;
    dogPursuit=36;
    dogSmoke=22;
    dogCue(SFX_HIT);
    gpLine(22,"CRASH! COPS CLOSING IN!");
    dogHud();
}

// The meter measures bumper separation in pixels. The cruiser follows the
// previous lane, gaining through storefronts and losing ground on open road.
static void dogChase(u16 held)
{
    u8 old=dogLead;
    u8 slot=dogTick&15;
    dogCopY=dogTrail[slot];
    dogTrail[slot]=dogY;
    if (dogPursuit)
    {
        --dogPursuit;
        --dogLead;
    }
    else if (!(held&KEY_B))
    {
        if (!(dogTick&1)) --dogLead;
    }
    else if (dogBoost)
    {
        --dogBoost;
        if (dogLead<80) ++dogLead;
    }
    else if (dogRoad>=125 && dogRoad<=DOG_RACK)
    {
        if (!(dogTick&7)) --dogLead;
    }
    else if (!(dogTick&15) && dogLead<80) ++dogLead;
    if (old!=dogLead) dogHud();
    if (!dogLead)
    {
        dogCopY=dogY;
        dogLose();
    }
}

static void updateDog(u16 held,u16 pressed)
{
    const struct Shop *s=&shops[dogDistrict][dogShop];
    u8 speed;
    if (dogCueWait) --dogCueWait;
    if (phase==DOG_LOSS)
    {
        if (pressed&KEY_START) dogStart();
        return;
    }
    if (phase!=DOG_PLAY) return;
    if (dogWait)
    {
        if (!--dogWait) { ++dogDistrict; dogStart(); }
        return;
    }
    if (!dogStarted)
    {
        if (!(held&KEY_B)) return;
        dogStarted=1;
        dogCue(SFX_SIREN);
        gpLine(24,"B GAS  UP/DOWN LANES  A SMASH");
    }
    ++dogTick;
    if (dogSmoke) --dogSmoke;
    if (dogBits) --dogBits;
    if ((held&KEY_UP) && dogY>109) dogY=dogY<112 ? 109 : dogY-3;
    else if ((held&KEY_DOWN) && dogY<171) dogY=dogY>168 ? 171 : dogY+3;
    // Half-pixel steps raise the chase pace to 3.5, 4 and 4.5 pixels per tick.
    speed=dogDistrict==0 ? 3+(dogTick&1) : dogDistrict==1 ? 4 : 4+(dogTick&1);
    if (!(held&KEY_B) || dogSmoke>10) speed=2;
    dogPan+=speed;
    dogRoad+=speed;
    dogChase(held);
    if (phase==DOG_LOSS) return;
    if (!dogGlass && dogRoad>=DOG_STORE-126 && dogRoad<=DOG_STORE-18)
    {
        if (dogY<=121)
        {
            if (!dogArmed) gpLine(22,"A NOW! BREAK THE WINDOW!");
            if (pressed&KEY_A) dogArmed=1;
            if (dogArmed && dogRoad>=DOG_STORE-51)
            {
                dogGlass=1;
                dogBits=19;
                dogCue(SFX_SHATTER);
                gpLine(22,s->suit==1 ? "GET THE SUIT IN THE MIDDLE!" : "GET THE SUIT AT THE BOTTOM!");
            }
        }
    }
    if (!dogGlass && dogRoad>DOG_STORE-18 && dogRoad<DOG_STORE)
    {
        if (dogY<=121) dogBump(1);
        else gpLine(22,"MISSED THE STORE!");
    }
    if (dogGlass && !dogGrab && distance(dogRoad,DOG_RACK)<=22 &&
        distance(dogY,109+s->suit*31)<=12)
    {
        dogGrab=1;
        ++dogSuits;
        dogScore+=1000;
        dogBoost=24;
        dogHud();
        gpLine(22,dogLoot[dogShop]);
        dogCue(SFX_LOOT);
    }
    if (distance(dogRoad,DOG_FENCE)<=27)
    {
        if (distance(dogY,109+s->fence*31)<=14) dogBump(2);
        // Final district roadblocks leave one open lane.
        if (dogDistrict==2 && distance(dogY,s->fence==2 ? 140 : 171)<=14) dogBump(2);
    }
    if (s->car<3 && distance(dogRoad,DOG_CAR)<=25 && distance(dogY,109+s->car*31)<=14) dogBump(4);
    if (dogRoad<DOG_SPAN) return;
    if (dogShop<4) { ++dogShop; dogNextShop();return; }
    if (dogSuits<4) { dogLose();return; }
    dogScore+=dogLead*25;
    dogBank=dogScore;
    if (dogDistrict==2)
    {
        phase=DOG_WIN;
        markClear();
        gpLine(22,"STILL LOOKING FOR THE GUY!");
        gpLine(24,replaying ? "START  /  LEVEL SELECT" : "START  /  FINISH SEASON");
        return;
    }
    dogWait=80;
    dogCue(SFX_RIBBON);
    gpLine(22,"LOST THEM! KEEP THE SUITS!");
    gpLine(24,"NEXT DISTRICT AHEAD...");
}

static void dogPiece(u8 slot,s16 x,s16 y,u16 tile,u8 pal)
{
    if (x<=-32 || x>=256) oamSetVisible(slot,OBJ_HIDE);
    else oamSet(slot,x,y,3,0,0,tile,pal);
}
static void dogWide(u8 slot,s16 x,s16 y,u16 tile,u8 pal)
{
    dogPiece(slot,x,y,tile,pal);
    dogPiece(slot+4,x+32,y,tile+4,pal);
}
static void drawDog(void)
{
    const struct Shop *s=&shops[dogDistrict][dogShop];
    s16 base=DOG_X-dogRoad;
    s16 glass=base+DOG_STORE-32;
    s16 nose=DOG_X-32+(dogBits>12 ? 5 : 0);
    u8 y=dogY-32;
    if (dogSmoke && (dogSmoke&4)) y-=2;
    dogWide(0,nose,y,(dogTick&8) ? 8 : 0,3);
    if (dogSuits) dogPiece(8,nose+7,y-19,dogSuits>=4 ? 140 : 448+(dogSuits-1)*4,4);
    else oamSetVisible(8,OBJ_HIDE);
    if (phase==DOG_WIN || dogWait)
    {
        oamSetVisible(12,OBJ_HIDE);
        oamSetVisible(16,OBJ_HIDE);
    }
    else dogWide(12,DOG_X-78-dogLead,dogCopY-32,(frame&16) ? 72 : 64,3);
    if (dogSmoke) dogPiece(20,nose-8,y,204,5);
    else oamSetVisible(20,OBJ_HIDE);
    if (!dogGlass) dogWide(24,glass,77,192,5);
    else
    {
        oamSetVisible(24,OBJ_HIDE);
        oamSetVisible(28,OBJ_HIDE);
    }
    dogWide(32,glass,45,384,6);
    if (dogBits)
    {
        dogPiece(40,glass+dogBits,65+dogBits,200,5);
        dogPiece(44,glass+50-dogBits,89-dogBits,200,5);
    }
    else { oamSetVisible(40,OBJ_HIDE); oamSetVisible(44,OBJ_HIDE); }
    if (dogGlass && !dogGrab)
    {
        // The jacket flies out of the smashed display, then settles in its lane.
        s16 flight=dogBits*dogBits;
        dogPiece(48,base+DOG_RACK-16-(flight>>1),77+s->suit*31-(s->suit*flight>>4),128,4);
    }
    else oamSetVisible(48,OBJ_HIDE);
    dogPiece(52,base+DOG_FENCE-16,77+s->fence*31,132,4);
    if (dogDistrict==2) dogPiece(60,base+DOG_FENCE-16,s->fence==2 ? 108 : 139,132,4);
    else oamSetVisible(60,OBJ_HIDE);
    if (s->car<3) dogPiece(56,base+DOG_CAR-16,77+s->car*31,136,4);
    else oamSetVisible(56,OBJ_HIDE);
}

static u16 scoreForLevel(void)
{
    switch (selection)
    {
    case TURBO_TEAM: return turboPoints;
    case BOTH_WAYS: return cafePoints;
    case MUDPIES: return mudPoints;
    case BABY_OF_THE_YEAR: return babyScore;
    case FOCUS_GROUP: return 10000u+gpRims*1000u+(gpDistance-gpPaul)/2u;
    case NACHOS: return 9000u+houseSeconds*500u+(3-houseStrikes)*1000u;
    case BIKER: return 9000u+bikeSecs*400u;
    case HOG: return hogPoints;
    case TUG: return tugHit*150+tugPerfect*150;
    case WILSON: return wigPoints;
    case PINK: return 8000+pinkSecs*500+(3-pinkHits)*1000+pinkClock*5;
    case HOT_DOG: return dogScore;
    case CAROL: return carolPoints+armor*500+2800;
    }
    return 0;
}

static void launchLevel(void)
{
    resetScene();
    clearMenuText();
    line(8, ""); line(13, ""); line(15, "");

    setScreenOff();
    // Load only at level boundaries. Retries and subrooms keep the beat.
    spcLoad(selection);
    if (selection!=TUG) spcPlay(0);
    dmaCopyCGram(&runner_palette, 128, 32);
    setScreenOn();
    switch (selection)
    {
    case TURBO_TEAM: beginTurbo(); break;
    case BOTH_WAYS: beginCafe(); break;
    case MUDPIES: beginMudRoom(0); break;
    case BABY_OF_THE_YEAR: beginBabyEscape(); break;
    case FOCUS_GROUP: beginFocus(); break;
    case NACHOS: beginNachos(); break;
    case BIKER: beginBiker(); break;
    case HOG: beginHog(); break;
    case TUG: beginTug(); break;
    case WILSON: beginWilson(0); break;
    case PINK: beginPink(); break;
    case HOT_DOG: dogStart(); break;
    case CAROL: carolGuns=1; beginCarol(0); break;
    }
}

struct LevelIntro { const char *name, *goal, *detail, *controls; };
static const struct LevelIntro intros[] = {
    {"BOTH WAYS", "BREW. PASS THE INTERVIEW.", "ECHO 3 ORDERS. PULL THE DOOR.", "D-PAD: WALK/CHOOSE    A: ACT"},
    {"MUDPIES", "DELIVER 3 PER ROOM. 5 ROOMS.", "A: GIVE RECEIPT TO YOUR WIFE.", "D-PAD: MOVE/CLIMB  B: JUMP"},
    {"BABY OF THE YEAR", "GET 3 CROWNS. ESCAPE THE FANS.", "TEAL ARROWS GIVE LONG DASHES.", "D-PAD RUN  B DASH PAST CAMERAS"},
    {"FOCUS GROUP GRAND PRIX", "STINK PAUL. WIN BOTH RACES.", "RUNOFF: GET 3 GOLD WHEELS.", "HOLD B: GAS  TAP A: VENT STINK"},
    {"LOADED NACHOS: HOUSE RULES", "CRACK BEEF AND CHEESE TO DROP.", "3 PLATTERS. WATCH THEM MOVE!", "D-PAD: RUN / CLIMB   A: EAT"},
    {"BIKER GUY","7 BLOCKS. LAST 2 NEED BOTH.","ONE CRASH RESTARTS THE RIDE.","B GAS  A HOP  UP/DOWN LANES"},
    {"INSTAGRAM / BEST HOG","OUTEAT BOTH FRIENDS. 4 HEATS.","TAP A WHEN STAR HITS GOLD.","3 BITES? HOLD B TO SWALLOW."},
    {"RIVER MOUNTAIN HIGH","COPY THE DANCE. HIT 54 OF 68.","MATCH ICONS AT THE GOLD BOX.","LEFT / RIGHT / UP   A: TUG"},
    {"WILSON'S TOUPEES","SPOT THE TILT. TRACK THE MAN.","4 PARTIES. 3 MISSES LOSE.","D-PAD MOVE   A GRAB   B ROAR"},
    {"PINK BAG","GET HOME FOR THE FAMILY PHOTO!","4 DISTRICTS. 3 HITS AND OUT!","RIGHT RUN  B JUMP  DOWN SLIDE"},
    {"A CHRISTMAS CAROL","BLAST THE BONIES IN 4 STAGES!","GRAB GUNS. X SWAPS. A CHEER.","Y FIRE  B JUMP  UP/DOWN AIM"},
    {"HOT DOG CAR","SMASH GLASS IN THE TOP LANE.","GRAB 4 SUITS PER DISTRICT.","B GAS  UP/DOWN STEER  A SMASH"}
};

static void loadSlate(void)
{
    setScreenOff();
    dmaCopyVram(&slate_tiles, DOOR_TILES, &slate_tiles_end - &slate_tiles);
    dmaCopyVram(&slate_map, DOOR_OPEN_MAP, 2048);
    bgSetGfxPtr(1, DOOR_TILES);
    bgSetMapPtr(1, DOOR_OPEN_MAP, SC_32x32);
    bgSetScroll(1, 0, 0);
}

static u8 nextCard(u8 level)
{
    return level==saveData[NEXT_LEVEL] && !cleared(level);
}

static void loadGalleryPage(void)
{
    if (selection<GALLERY_SIZE)
    {
        dmaCopyVram(&gallery_tiles,DOOR_TILES,&gallery_tiles_end-&gallery_tiles);
        dmaCopyVram(&gallery_map,ROOM_MAP,2048);
    }
    else
    {
        dmaCopyVram(&gallery_two_tiles,DOOR_TILES,&gallery_two_tiles_end-&gallery_two_tiles);
        dmaCopyVram(&gallery_two_map,ROOM_MAP,2048);
    }
}

static void drawReplayList(void)
{
    u8 first=selection<GALLERY_SIZE ? 0 : GALLERY_SIZE;
    u8 i,slot=16,x=(selection%GALLERY_COLS)*64,y=25+((selection-first)/GALLERY_COLS)*64;
    const char *name="TURBO TIME";
    char label[]="00/00  ";
    if (selection==NACHOS) name="LOADED NACHOS";
    else if (selection) name=intros[selection-1].name;
    label[0]+=(selection+1)/10;
    label[1]+=(selection+1)%10;
    label[3]+=SKETCH_COUNT/10;
    label[4]+=SKETCH_COUNT%10;
    line(24,"");
    line(1,first ? "   LEVEL SELECT    PAGE 2/2" : "   LEVEL SELECT    PAGE 1/2");
    line(21,"  D-PAD: MOVE     L/R: PAGE");
    consoleDrawText(2,24,"%s%s",label,name);
    if (cleared(selection) && bestScore(selection))
    {
        line(26,"");
        consoleDrawText(1,26,"BEST %05u   A:PLAY   B:BACK",bestScore(selection));
    }
    else if (nextCard(selection)) line(26," NEXT   A/START: PLAY  B: BACK");
    else line(26,cleared(selection) ? " CLEARED  A: REPLAY    B: BACK" : " LOCKED   WIN IN ORDER B: BACK");
    // The border sits in the gutter so it never covers the illustration.
    oamSet(0,x,y,3,0,0,384,6);
    oamSet(4,x+56,y,3,1,0,384,6);
    oamSet(8,x,y+56,3,0,1,384,6);
    oamSet(12,x+56,y+56,3,1,1,384,6);
    for (i=8;i<56;i+=8)
    {
        oamSet(slot,x+i,y,3,0,0,385,6);
        oamSet(slot+4,x+i,y+56,3,0,1,385,6);
        oamSet(slot+8,x,y+i,3,0,0,386,6);
        oamSet(slot+12,x+56,y+i,3,1,0,386,6);
        slot+=16;
    }
    for (i=first;i<first+GALLERY_SIZE;++i)
    {
        u16 icon=388;
        if (i>=SKETCH_COUNT) { oamSetVisible(slot,OBJ_HIDE); slot+=4; continue; }
        if (cleared(i)) icon=387;
        else if (nextCard(i)) icon=389;
        oamSet(slot,49+(i%GALLERY_COLS)*64,31+((i-first)/GALLERY_COLS)*64,3,0,0,icon,6);
        slot+=4;
    }
}

static void openReplayList(void)
{
    u8 i;
    spcStop();
    resetScene();
    clearMenuText();
    clearDialogue();
    setScreenOff();
    loadGalleryPage();
    dmaCopyCGram(&gallery_colors,48,128);
    dmaCopyVram(&gallery_icons,0x3800,192);
    dmaCopyCGram(&gallery_ink,224,32);
    bgSetGfxPtr(1,DOOR_TILES);
    bgSetMapPtr(1,ROOM_MAP,SC_32x32);
    bgSetScroll(1,4,3);
    for (i=0;i<112+4*GALLERY_SIZE;i+=4) oamSetEx(i,OBJ_SMALL,OBJ_HIDE);
    phase=LEVEL_SELECT;
    line(2,"");
    line(22,"");
    drawReplayList();
    setScreenOn();
}

static void clearReplayList(void)
{
    u8 i;
    for (i=0;i<112+4*GALLERY_SIZE;i+=4) oamSetEx(i,OBJ_SMALL,OBJ_HIDE);
    setScreenOff();
    dmaCopyVram(&room_map,ROOM_MAP,2048);
    bgSetScroll(1,0,0);
    dmaCopyCGram(&ad_palette,48,32);
    line(1,"");
    line(21,"");
    line(26,"");
    setScreenOn();
}

static const char *scoreHints[]={
    "BONUS: ACCURACY AND SPEED",
    "BONUS: FEWER RETRIES",
    "BONUS: ESCAPE TIME",
    "BONUS: RIMS AND WINNING MARGIN",
    "BONUS: TIME AND FEWER STRIKES",
    "BONUS: TIME LEFT ON ARRIVAL",
    "BONUS: CENTER BITES AND LEAD",
    "BONUS: PERFECT BEATS",
    "BONUS: TIME AND UNUSED ROARS",
    "BONUS: TIME AND CLEAN CLOTHES",
    "BONUS: BONIES AND ARMOR",
    "BONUS: EXTRA SUITS AND LEAD"
};

static void startLevel(u8 level)
{
    char number[]="SEASON ONE      LEVEL 00 OF 00";
    const struct LevelIntro *intro;
    selection = level;
    if (level == TURBO_TEAM)
    {
        launchLevel();
        return;
    }
    intro = &intros[level - 1];
    resetScene();
    clearMenuText();
    clearDialogue();
    loadSlate();
    phase = LEVEL_CARD;
    number[22]+=(level+1)/10;
    number[23]+=(level+1)%10;
    number[28]+=SKETCH_COUNT/10;
    number[29]+=SKETCH_COUNT%10;
    line(2,number);
    line(8, intro->name);
    line(13, intro->goal);
    line(15, intro->detail);
    line(19,scoreHints[level-1]);
    line(22, intro->controls);
    line(24, "PRESS START");
    if (bestScore(level)) consoleDrawText(16,24,"BEST %05u",bestScore(level));
    setScreenOn();
}

static void updateGame(u16 held, u16 pressed)
{
    if (phase == MENU)
    {
        if (pressed & (KEY_UP | KEY_DOWN))
        {
            if (saveData[NEXT_LEVEL]==SKETCH_COUNT)
                titleOption=titleOption==START_NEW ? SELECT_LEVEL : START_NEW;
            else
                titleOption = (titleOption + ((pressed & KEY_DOWN) ? 1 : TITLE_OPTIONS - 1)) % TITLE_OPTIONS;
            drawTitleOptions();
            spcPlaySound(SFX_MENU);
        }
        if (pressed & (KEY_START | KEY_A))
        {
            if (titleOption == SELECT_LEVEL)
            {
                selection = TURBO_TEAM;
                openReplayList();
                return;
            }
            if (titleOption == CONTINUE_GAME && !canContinue()) return;
            if (titleOption == START_NEW)
            {
                saveData[NEXT_LEVEL] = 0;
                consoleCopySram(saveData, sizeof(saveData));
            }
            startLevel(saveData[NEXT_LEVEL]);
        }
        return;
    }
    if (phase == LEVEL_SELECT)
    {
        if (pressed & (KEY_B | KEY_SELECT))
        {
            clearReplayList();
            showMenu();
            titleOption = SELECT_LEVEL;
            drawTitleOptions();
        }
        else if (pressed & (KEY_UP | KEY_DOWN | KEY_LEFT | KEY_RIGHT | KEY_L | KEY_R))
        {
            u8 prior=selection;
            if (pressed & (KEY_L | KEY_R))
            {
                selection=(selection+GALLERY_SIZE)%(2*GALLERY_SIZE);
                if (selection>=SKETCH_COUNT) selection=GALLERY_SIZE;
            }
            else if (pressed & (KEY_LEFT | KEY_RIGHT))
                selection=(selection+((pressed&KEY_RIGHT) ? 1 : SKETCH_COUNT-1))%SKETCH_COUNT;
            else
            {
                u8 col=selection%GALLERY_COLS;
                u8 rows=(SKETCH_COUNT+GALLERY_COLS-1-col)/GALLERY_COLS;
                selection=col+GALLERY_COLS*((selection/GALLERY_COLS+((pressed&KEY_DOWN) ? 1 : rows-1))%rows);
            }
            if (prior/GALLERY_SIZE!=selection/GALLERY_SIZE)
            {
                setScreenOff();
                loadGalleryPage();
                drawReplayList();
                setScreenOn();
            }
            else drawReplayList();
        }
        else if ((pressed & (KEY_START | KEY_A)) && (cleared(selection) || nextCard(selection)))
        {
            clearReplayList();
            replaying = !nextCard(selection);
            startLevel(selection);
        }
        return;
    }
    if (pressed & KEY_SELECT)
    {
        clearDialogue();
        line(8, ""); line(13, ""); line(15, "");
        if (replaying) openReplayList();
        else showMenu();
        return;
    }
    if (phase == LEVEL_CARD)
    {
        if (pressed & KEY_START) launchLevel();
        return;
    }
    if (phase == CAFE)
    {
        updateCafe(held, pressed);
        return;
    }
    if ((pressed & KEY_START) && (phase == RESULTS || phase == DOOR_WIN ||
        phase == MUD_WIN || phase == BABY_WIN || phase == FOCUS_WIN || phase == NACHO_WIN || phase == BIKE_WIN || phase == HOG_WIN || phase == TUG_WIN || phase == WIG_WIN || phase == PINK_WIN || phase == CAROL_WIN || phase == DOG_WIN))
    {
        if (replaying) openReplayList();
        else if (selection + 1 == SKETCH_COUNT) showMenu();
        else startLevel(selection + 1);
        return;
    }

    if (phase >= DOG_PLAY) { updateDog(held,pressed); return; }
    if (phase >= CAROL_PLAY) { updateCarol(held,pressed); return; }
    if (phase >= PINK_PLAY) { updatePink(held,pressed); return; }
    if (phase >= WIG_PLAY) { updateWilson(held,pressed); return; }
    if (phase >= TUG_PLAY) { updateTug(pressed); return; }
    if (phase >= HOG_PLAY) { updateHog(held,pressed); return; }
    if (phase >= BIKE_PLAY) { updateBiker(held,pressed); return; }
    if (phase >= NACHO_PLAY)
    {
        updateNachos(held, pressed);
        return;
    }
    if (phase >= FOCUS_PLAY)
    {
        updateFocus(held, pressed);
        return;
    }

    if (phase >= BABY_READY)
    {
        updateBaby(held, pressed);
        return;
    }

    if (phase >= MUD_PLAY)
    {
        updateMud(held, pressed);
        return;
    }

    if (phase >= DOOR_PLAY)
    {
        updateDoor(pressed);
        return;
    }

    if (phase == ART_BOOKS)
    {
        if (pressed & KEY_START)
            enterWing(0);
        return;
    }
    if (phase == TURBO_BRIEF && (pressed & KEY_START))
    {
        line(19,"");
        enterWing(0);
        return;
    }
    if (phase == RACE)
        updateRace(held, pressed);
}

// Walk around the near end of each piece, including the long dining table.
static s16 crewFootY(s16 x, u8 worker)
{
    s16 base = 133 + worker * 7, y = base;
    u8 i;
    for (i = 0; i < 4; ++i)
    {
        const struct Obstacle *piece = &obstacles[courseIndex][i];
        s16 gap = x < piece->left ? piece->left - x : x - piece->right;
        s16 lane = piece->front + 4 + worker * 3;
        if (gap > 7) lane -= gap - 7;
        if (lane > y) y = lane;
    }
    return y;
}

static void drawRace(u16 pose)
{
    static const u16 stride[3][4]={{4,384,388,384},{68,392,396,392},{132,448,452,448}};
    u8 i;
    u16 crewPose;
    s16 x;
    u16 step=(frame>>1)&3;
    if (!height && pose==STRIDE_TILE)
        oamSet(32,playerX-camera+(facingLeft ? 8+step : -16-step),playerY-7-step,2,facingLeft,0,232+step,0);
    else oamSetVisible(32,OBJ_HIDE);
    // Fixtures repeat every 64px. Draw only the visible section of the strip.
    for (i=0;i<5;++i)
    {
        u16 slot=40+i*4;
        u16 offset=(camera>>6)+i;
        x=(offset<<6)-camera;
        if (!derby && wing==3 && x>=-35 && x<228)
            oamSet(slot,x+28,92,2,0,0,236+(((frame>>2)+offset)&3),0);
        else if (!derby && wing==4 && x>=-51 && x<212)
        {
            u16 drop=(frame+offset*11)&31;
            oamSet(slot,x+44,82+(drop<24 ? drop : 24),2,0,0,248+(drop>>3),0);
        }
        else oamSetVisible(slot,OBJ_HIDE);
    }
    if (pose==STRIDE_TILE) pose=stride[0][(frame>>2)&3];
    oamSet(0, playerX - camera - 16, playerY - 32 - (height >> 4), 3, facingLeft, 0, pose, 0);
    if (derby) oamSetVisible(16,OBJ_HIDE);
    else oamSet(16, 8, 163, 3, 0, 0, 208 + signal, 0);
    x=(wing==3 ? 264 : 364)-camera;
    if (gloveNeeded && x<271)
        oamSet(28,x-16,(wing==3 ? 94 : 130)-((frame>>3)&1),3,wing==4,0,196,0);
    else oamSetVisible(28,OBJ_HIDE);
    oamSet(12, playerX - camera - 4, playerY - 4, 2, 0, 0, SHADOW_TILE, 0);
    for (i = 0; i < 2; ++i)
    {
        s16 worldX = (derby ? rivals[i] : crewLead + i * 34) - wing * WING_DISTANCE;
        s16 footY = derby ? 120+i*44 : crewFootY(worldX, i);
        s16 lift=0;
        u8 lookLeft = turboReturn || (signal == INSPECTION && playerX < worldX);
        x = worldX - camera;
        if (x < -16 || x > 271 || (derby && (worldX<16 || worldX>FINISH_X)))
        {
            oamSetVisible(4 + i * 4, OBJ_HIDE);
            oamSetVisible(20 + i * 4, OBJ_HIDE);
            continue;
        }
        crewPose = (i + 1) * CHARACTER_TILE_STRIDE;
        if (signal == FREE_RUN)
            crewPose = stride[i+1][(worldX >> 2)&3];
        else if (signal == INSPECTION)
            crewPose += POSE_TILE;
        if (derby)
        {
            u8 j;
            if (startClock) crewPose=(i+1)*CHARACTER_TILE_STRIDE;
            for (j=0;j<4;++j)
            {
                const struct Obstacle *piece=&obstacles[courseIndex][j];
                s16 gap=worldX<piece->left ? piece->left-worldX : worldX-piece->right;
                if (footY>=piece->back && footY<=piece->front && gap<24)
                {
                    lift=gap>0 ? 24-gap : 24;
                    crewPose=(i+1)*CHARACTER_TILE_STRIDE+VAULT_TILE;
                    break;
                }
            }
        }
        oamSet(20 + i * 4, x - 4, footY - 4, 2, 0, 0, SHADOW_TILE, 0);
        oamSet(4 + i * 4, x - 16, footY - 32 - lift, 3, lookLeft, 0,
               crewPose, i + 1);
    }
}

int main(void)
{
    u16 held, pressed;
    u8 pose;

    setScreenOff();
    initSound();
    // SNESMOD registers multi-bank modules in reverse bank order.
    spcSetBank(&SOUNDBANK__1);
    spcSetBank(&SOUNDBANK__0);
    consoleInitDefaultText(7);
    bgSetGfxPtr(0, 0x3000);
    bgSetMapPtr(0, 0x6800, SC_32x32);
    bgInitTileSet(1, &room_tiles, &room_palette, 0,
                  &room_tiles_end - &room_tiles, 32, BG_16COLORS, ROOM_TILES);
    dmaCopyVram(&door_calm, DOOR_CALM_MAP, 2048);
    dmaCopyVram(&door_strain, DOOR_STRAIN_MAP, 2048);
    dmaCopyVram(&door_drool, DOOR_DROOL_MAP, 2048);
    dmaCopyCGram(&door_palette, 16, 32);
    bgInitMapSet(1, &room_map, 2048, SC_32x32, ROOM_MAP);
    dmaCopyVram(&menu_map, MENU_MAP, 2048);
    dmaCopyVram(&office_map, OFFICE_MAP, 2048);
    dmaCopyVram(&bedroom_map, BEDROOM_MAP, 2048);
    dmaCopyCGram(&title_palette, 32, 10);
    dmaCopyCGram(&ad_palette, 48, 32);
    oamInitGfxSet(&runner_tiles, &runner_tiles_end - &runner_tiles,
                  &runner_palette, 96, 0, 0x2000, OBJ_SIZE8_L32);
    oamSetEx(0, OBJ_LARGE, OBJ_SHOW);
    oamSetEx(4, OBJ_LARGE, OBJ_SHOW);
    oamSetEx(8, OBJ_LARGE, OBJ_SHOW);
    setMode(BG_MODE1, 0);
    bgSetDisable(2);
    bgSetScroll(0, 0, 0);
    bgSetScroll(1, 0, 0);

    loadProgress();
    showMenu();
    setScreenOn();

    while (1)
    {
        WaitForVBlank();
        if (phase==FOCUS_PLAY && gpSkyLap!=gpLap)
        {
            dmaCopyCGram(&gp_skies+((u16)gpLap<<5),80,32);
            if (gpLap==0 || gpLap==3)
            {
                if (gpLap==3) dmaCopyCGram(&gp_night,96,32);
                else dmaCopyCGram(&gp_verge,96,32);
            }
            gpSkyLap=gpLap;
            gpPanColumn=0;
        }
        // A left-to-right panorama wipe costs just 640 DMA bytes per vblank.
        if (phase==FOCUS_PLAY && gpPanColumn<8)
        {
            u16 chunk=(u16)gpPanColumn*640;
            dmaCopyVram(&gp_panoramas+(u16)gpLap*5120+chunk,DOOR_TILES+(chunk>>1),640);
            ++gpPanColumn;
        }
        if (phase==FOCUS_PLAY)
            dmaCopyCGram(&gp_kerbs+((gpDistance>>1)&24)+(gpLap==3 ? 32 : 0),107,8);
        if (phase>=BIKE_PLAY && phase<=BIKE_LOSS) bikePan();
        if (phase>=BABY_READY && phase<=BABY_LOSS) bgSetScroll(1,carpetPan,0);
        if (phase>=DOG_PLAY) bgSetScroll(1,(dogPan>>2)&511,0);
        else if (phase>=CAROL_PLAY) bgSetScroll(1,carolRoad&511,0);
        else if (phase>=PINK_PLAY)
        {
            pinkPan();
            if (pinkHurt==48 && pinkHits<3)
                dmaCopyCGram(&pink_blush+(pinkHits-1)*6,180,6);
        }
        if (phase == RACE)
            bgSetScroll(1, camera, 0);
        ++frame;
        held = padsCurrent(0);
        pressed = padsDown(0);
        updateGame(held, pressed);
        if (scorePending)
        {
            u8 scoreRow=selection==FOCUS_GROUP ? 2 : 1;
            scorePending=0;
            line(scoreRow,"");
            consoleDrawText(2,scoreRow,newBest ? "SCORE %05u   NEW BEST %05u" :
                                          "SCORE %05u       BEST %05u",runScore,bestScore(selection));
        }
        spcProcess();
        if (phase == LEVEL_CARD || phase == LEVEL_SELECT) continue;
        if (phase==DOOR_PLAY || phase==DOOR_WIN)
        {
            drawPull();
            continue;
        }
        if (phase == CAFE)
        {
            if (cafeStage == BREW_COFFEE)
            {
                if (brewRest) oamSetVisible(8,OBJ_HIDE);
                else oamSet(8,brewX-4,151,3,0,0,209,1);
            }
            else if (cafeStage != INTERVIEW && cafeStage != RESPONSE)
            {
                oamSet(8, cafeX - 4, cafeY - 4, 2, 0, 0, SHADOW_TILE, 0);
                oamSet(0, cafeX - 16, cafeY - 32, 3, cafeFacingLeft, 0,
                       cafeWalking && (frame & 8) ? STRIDE_TILE : 0, 0);
                if (cafeStage == TAKE_SEAT)
                    oamSet(4, cafeX + (cafeFacingLeft ? -10 : 5), cafeY - 16,
                           3, 0, 0, 208, 0);
            }
            continue;
        }
        if (phase>=DOG_PLAY) { drawDog(); continue; }
        if (phase>=CAROL_PLAY) { drawCarol(); continue; }
        if (phase>=PINK_PLAY) { drawPink(); continue; }
        if (phase>=WIG_PLAY) { drawWilson(); continue; }
        if (phase>=TUG_PLAY) { drawTug(); continue; }
        if (phase>=HOG_PLAY) { drawHog(); continue; }
        if (phase>=BIKE_PLAY) { drawBiker(); continue; }
        if (phase >= NACHO_PLAY)
        {
            drawNachos();
            continue;
        }
        if (phase >= FOCUS_PLAY)
        {
            drawFocus();
            continue;
        }
        if (phase >= BABY_READY)
        {
            drawBaby();
            continue;
        }
        if (phase >= MUD_PLAY)
        {
            drawMud(held);
            continue;
        }
        if (phase == MENU || phase == TURBO_BRIEF || phase == RESULTS || phase == ART_BOOKS || phase >= DOOR_PLAY)
        {
            oamSetVisible(0, OBJ_HIDE);
            oamSetVisible(4, OBJ_HIDE);
            oamSetVisible(8, OBJ_HIDE);
            oamSetVisible(12, OBJ_HIDE);
            oamSetVisible(16, OBJ_HIDE);
            oamSetVisible(20, OBJ_HIDE);
            oamSetVisible(MUD_RECEIPT_OAM, OBJ_HIDE);
            oamSetVisible(28, OBJ_HIDE);
            oamSetVisible(32, OBJ_HIDE);
            oamSetVisible(36, OBJ_HIDE);
            continue;
        }
        pose = 0;
        if (height > tableSurface(playerX, playerY))
            pose = VAULT_TILE;
        else if (held & (KEY_LEFT | KEY_RIGHT | KEY_UP | KEY_DOWN))
            pose = STRIDE_TILE;
        drawRace(derby && startClock ? 0 : pose);
    }
    return 0;
}
