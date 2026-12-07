"""Builds queue.json: posting order, caption and first comment for every video."""
import json

TAGS = "#geraldwigglesworth #funnyshirts"

# filename -> (caption line, extra hashtag)
CAP = {
 # Christmas (posted first, before the 25th)
 "501_c1_playdead+01.mp4": ("Merry Christmas. I'm playing dead until January.", "#christmas"),
 "503_c3_santa+03.mp4": ("Santa asked if I've been good. I asked him to define good.", "#christmas"),
 "504_c4_carolers+04.mp4": ("Joined the carolers. They did not ask me to.", "#christmascarols"),
 "505_c5_wrap+05.mp4": ("Wrapped my own present. Again.", "#giftwrapping"),
 "506_c6_ice_rink+06.mp4": ("Ice skating is just falling with extra steps.", "#iceskating"),
 "507_c7_eggnog+07.mp4": ("My Christmas spirit is 40 proof.", "#eggnog"),
 "508_c8_turkey+08.mp4": ("Emotionally basted. Ready for dinner.", "#christmasdinner"),
 "gerald-13-merry-christmas-i-m-playing-dead-until-january.mp4": ("See you in January.", "#christmas"),
 "gerald-14-my-christmas-spirit-is-40-proof.mp4": ("Festive. Allegedly.", "#christmasspirit"),
 "gerald-15-i-knocked-over-the-tree-and-i-d-do-it-again.mp4": ("No regrets. None.", "#christmastree"),
 "gerald-16-dear-santa-define-good.mp4": ("Dear Santa, it depends what you mean by good.", "#santa"),
 "gerald-17b-merry-and-mildly-feral.mp4": ("Merry and mildly feral.", "#christmas"),
 "gerald-24-tis-the-season-to-be-feral.mp4": ("'Tis the season.", "#holidayseason"),
 # Main set
 "201_penalty.mp4": ("Took one penalty. Retired immediately.", "#football"),
 "203_wedding_dance.mp4": ("Nobody asked me to dance. I danced anyway.", "#weddingdance"),
 "204_goose_chase.mp4": ("The goose started it.", "#goose"),
 "205_runway.mp4": ("Fashion week was not ready.", "#runway"),
 "206_lift_freeze.mp4": ("When the lift stops between floors.", "#elevator"),
 "207_boardroom.mp4": ("Quarterly results presentation.", "#officehumor"),
 "208_mall_wind.mp4": ("Hair by the mall entrance fan.", "#mall"),
 "209_grannies_linedance.mp4": ("The grannies have accepted me.", "#linedance"),
 "210_automatic_door.mp4": ("The automatic door and I have history.", "#fail"),
 "211_gym_1kg.mp4": ("Personal best: 1kg.", "#gymhumor"),
 "212_grwm_spirit_level.mp4": ("Get ready with me: precision edition.", "#grwm"),
 "213_treadmill_shuffle.mp4": ("Cardio, but make it a choice.", "#treadmill"),
 "214_ballet.mp4": ("Classically untrained.", "#ballet"),
 "215_cafe_360.mp4": ("Ordered a flat white. Made it everyone's problem.", "#coffee"),
 "216_rooftop_dance.mp4": ("Main character on a Tuesday.", "#dance"),
 "217_yoga.mp4": ("Inner peace loading.", "#yoga"),
 "218_dj_bass_drop.mp4": ("Waited all night for this drop.", "#dj"),
 "219_airport_scanner.mp4": ("Random selection, apparently.", "#airport"),
 "220_karaoke.mp4": ("Hit every note. Some of them twice.", "#karaoke"),
 "221_beach_run.mp4": ("Baywatch audition tape.", "#beach"),
 "222_mannequin_tango.mp4": ("She didn't say no.", "#tango"),
 "223_vending_karate.mp4": ("The vending machine kept my dollar.", "#vendingmachine"),
 "224_barber_trim.mp4": ("Just a little off the top.", "#barber"),
 "225_goose_leash.mp4": ("Walking my emotional support goose.", "#goose"),
 "226_museum_statues.mp4": ("Blending in at the museum.", "#museum"),
 "227_flatpack.mp4": ("The instructions were a suggestion.", "#flatpack"),
 "229_tiny_car.mp4": ("Upgraded my ride.", "#tinycar"),
 "230_referee.mp4": ("The referee's decision is final.", "#referee"),
 "231_escalator.mp4": ("Escalators are a lifestyle.", "#escalator"),
 "232_goose_choir.mp4": ("Lead vocalist. Backing geese.", "#goose"),
 "233_arm_wrestle.mp4": ("Undefeated. Mostly.", "#armwrestling"),
 "234_bowling.mp4": ("Strike. Technically.", "#bowling"),
 "235_drivethru.mp4": ("Drive-thru, no car.", "#drivethru"),
 "236_interview_headspin.mp4": ("Any questions? No? Great.", "#jobinterview"),
 "237_speed_dating.mp4": ("Speed dating went great for me.", "#speeddating"),
 "238_pigeon_doc.mp4": ("A documentary about my nemesis.", "#pigeon"),
 "239_synchro_swim.mp4": ("Olympic hopeful.", "#synchronizedswimming"),
 "240_goose_portrait.mp4": ("Family portrait.", "#goose"),
 "241_wind_tunnel.mp4": ("Skydiving without the sky.", "#windtunnel"),
 "242_self_checkout.mp4": ("Unexpected item in the bagging area.", "#selfcheckout"),
 "243_walking_man.mp4": ("Green man means go.", "#walking"),
 "244_mechanical_bull.mp4": ("Eight seconds of greatness.", "#mechanicalbull"),
 "245_car_wash.mp4": ("Full service car wash.", "#carwash"),
 "246_cafe_spirit_level.mp4": ("Is this table level? Asking for me.", "#cafe"),
 "247_balloon.mp4": ("I just wanted the balloon.", "#balloon"),
 "248_ironing.mp4": ("Domestic god.", "#ironing"),
 "249_human_statue.mp4": ("Street performer. Unpaid.", "#streetperformer"),
 "250_revolving_door.mp4": ("Round three with the revolving door.", "#revolvingdoor"),
 "251_trampoline.mp4": ("Gravity is a suggestion.", "#trampoline"),
 "252_wedding_photobomb.mp4": ("I'm in the wedding album now.", "#photobomb"),
 "253_massage_chair.mp4": ("Relaxation level: concerning.", "#massagechair"),
 "254_hula_hoop.mp4": ("Hips don't lie. Hips do struggle.", "#hulahoop"),
 "255_fun_run.mp4": ("Fun run. Mostly run.", "#funrun"),
 "256_low_ceiling_bar.mp4": ("Tall enough to ride. Not tall enough to duck.", "#bar"),
 "400_r1_lift+33.mp4": ("Lift etiquette is a construct.", "#elevator"),
 "401_r2_runway+43.mp4": ("Walked the runway like I owned it. I did not.", "#fashion"),
 "403_r4_dj+46.mp4": ("Requested my own song.", "#dj"),
 "404_r5_airport+47.mp4": ("Airport security loves me.", "#airport"),
 "406_r7_goose_leash.mp4": ("He's friendly. Mostly.", "#goose"),
 "409_r9_armwrestle+61.mp4": ("Rematch. Same result.", "#armwrestling"),
 "410_r10_interview_headspin+27.mp4": ("Why should we hire you?", "#jobinterview"),
 "411_r11_synchro+12.mp4": ("Synchronised. Me and nobody.", "#swimming"),
 "413_r13_mech_bull+13_exact.mp4": ("The bull won this round.", "#mechanicalbull"),
 "414_r14_cafe+57a_exact.mp4": ("Coffee break, Gerald style.", "#coffee"),
 "417_r17_boardroom+44.mp4": ("Any other business?", "#officehumor"),
 "421_r6_barber+45.mp4": ("Fresh trim. Big decisions.", "#barber"),
 "423_r16_speed_dating+53.mp4": ("Round two of speed dating.", "#speeddating"),
 "601_n3_boxing_goose+15.mp4": ("Fight night: me vs the goose.", "#goose"),
 "602_n2_restaurant+14.mp4": ("Fine dining, Gerald edition.", "#restaurant"),
 "603_n6_lamppost+18.mp4": ("Singin' at the lamppost.", "#dance"),
 "604_n13_braai+28.mp4": ("Grill master. Self-appointed.", "#bbq"),
 "605_n22_cat+39.mp4": ("Not now kitten, daddy is busy.", "#cat"),
 "606_n19_treadmill+36.mp4": ("Leg day? Never heard of it.", "#treadmill"),
 "607_n24_yoga+48.mp4": ("Downward Gerald.", "#yoga"),
 "608_n26_lift+52.mp4": ("Lift music hits different.", "#elevator"),
 "610_n20_supermarket+37.mp4": ("Aisle 7 is my stage.", "#supermarket"),
 "611_n21_cheese_party+38.mp4": ("Brought cheese. Became the party.", "#cheese"),
 "612_n9_rooftop+21.mp4": ("Rooftop rave of one.", "#rooftop"),
 "613_n12_karaoke+26.mp4": ("Karaoke night. Nobody's leaving.", "#karaoke"),
 "614_n10_car_wash+22.mp4": ("Car wash. No car.", "#carwash"),
 "616_n14_grannies+30.mp4": ("Line dancing with the gang.", "#linedance"),
 "617_n17_ballet+34.mp4": ("Swan Lake but worse.", "#ballet"),
 "618_n18_carousel+35.mp4": ("Grown man. Carousel. No shame.", "#carousel"),
 "gerald-10-proud-homeowner.mp4": ("Proud homeowner.", "#homeowner"),
 "gerald-100-please-do-not-feed-the-gerald.mp4": ("Please do not feed the Gerald.", "#funny"),
 "gerald-103-my-council-has-advised-against-it.mp4": ("My council has advised against it.", "#funny"),
 "gerald-104-peasant-behavior.mp4": ("Peasant behaviour.", "#funny"),
 "gerald-105-brb-fighting-a-goose.mp4": ("BRB, fighting a goose.", "#goose"),
 "gerald-106-humble-swamp-peasant.mp4": ("Humble swamp peasant.", "#swamp"),
 "gerald-107-on-my-way-to-make-it-weird.mp4": ("On my way to make it weird.", "#funny"),
 "gerald-110-entering-my-swamp-era.mp4": ("Entering my swamp era.", "#swamp"),
 "gerald-112-low-iq-high-vibes.mp4": ("Low IQ. High vibes.", "#goodvibes"),
 "gerald-12-gerald.mp4": ("It's me. Gerald.", "#funny"),
 "gerald-1b-not-now-kitten-daddy-is-asserting-dominance.mp4": ("Not now kitten.", "#cat"),
 "gerald-21-emotionally-basted.mp4": ("Emotionally basted.", "#funny"),
 "gerald-26-no-text.mp4": ("No words needed.", "#funny"),
 "gerald-32-unbothered-moisturized-unemployed.mp4": ("Unbothered. Moisturised. Unemployed.", "#selfcare"),
 "gerald-33-playing-dead-at-work-since-2019.mp4": ("Playing dead at work since 2019.", "#officehumor"),
 "gerald-42-my-only-skill-is-yelling.mp4": ("My only skill is yelling.", "#funny"),
 "gerald-44-goblin-mode-business-casual.mp4": ("Goblin mode, business casual.", "#goblinmode"),
 "gerald-45-the-committee-has-reviewed-your-request-no.mp4": ("The committee has reviewed your request.", "#goose"),
 "gerald-49-respectfully-feral.mp4": ("Respectfully feral.", "#feral"),
 "gerald-51-gerald.mp4": ("Gerald, again.", "#funny"),
 "gerald-9-i-am-calm-and-rational.mp4": ("I am calm and rational.", "#funny"),
 "gerald-96-i-only-run-when-something-is-chasing-me.mp4": ("I only run when something is chasing me.", "#running"),
}

COMMENTS = [
    "This shirt is in the shop 👕 link in bio",
    "Want the shirt? Link in bio 👕",
    "Gerald's shirts live in the link in bio 👕",
    "Get the shirt before Gerald ruins it 👕 link in bio",
]

def order():
    names = list(CAP)
    xmas = [n for n in names if n.startswith("50") or n in (
        "gerald-13-merry-christmas-i-m-playing-dead-until-january.mp4",
        "gerald-14-my-christmas-spirit-is-40-proof.mp4",
        "gerald-15-i-knocked-over-the-tree-and-i-d-do-it-again.mp4",
        "gerald-16-dear-santa-define-good.mp4",
        "gerald-17b-merry-and-mildly-feral.mp4",
        "gerald-24-tis-the-season-to-be-feral.mp4")]
    rest = [n for n in names if n not in xmas]
    first = [n for n in rest if n[0] == "2"]                  # 200-series
    gerald = [n for n in rest if n.startswith("gerald")]
    remakes = [n for n in rest if n[0] in "46"]                # 400/600 remakes go last
    # interleave: 2 x 200-series, 1 gerald, repeat; then remakes mixed with leftover gerald
    main, gi = [], 0
    for i, n in enumerate(first):
        main.append(n)
        if i % 2 == 1 and gi < len(gerald):
            main.append(gerald[gi]); gi += 1
    tail, gl = [], gerald[gi:]
    for i, n in enumerate(remakes):
        tail.append(n)
        if i % 3 == 2 and gl:
            tail.append(gl.pop(0))
    tail += gl
    # Christmas: one per day (every other slot) before the 25th
    out, xi, mi = [], 0, 0
    seq = main + tail
    while xi < len(xmas):
        out.append(xmas[xi]); xi += 1
        out.append(seq[mi]); mi += 1
    out += seq[mi:]
    return out

if __name__ == "__main__":
    q = []
    for i, n in enumerate(order()):
        cap, tag = CAP[n]
        q.append({"file": n, "caption": f"{cap}\n\n{TAGS} {tag}",
                  "comment": COMMENTS[i % len(COMMENTS)]})
    assert len(q) == len(CAP) == len(set(x["file"] for x in q))
    json.dump(q, open("queue.json", "w"), indent=1, ensure_ascii=False)
    print(len(q), "videos ->", round(len(q) / 2), "days")
