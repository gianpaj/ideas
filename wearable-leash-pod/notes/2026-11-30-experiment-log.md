# Wearable leash pod experiment log

30 November 2026. Desk experiments on the saved Blender concept. The design target is a 2.2 m leash on a harness. The leash stays clipped to the dorsal ring. The person has control once they hold the handle.

## Opening observations

The static scene contains 146.3 mm of folded grey strap, about 7% of the target. Its webbing is 20 mm wide and 0.7 mm thick. The animation moves the webbing, sear and lid on separate keys. It can show the intended sequence even when those parts cannot drive each other. I used the saved geometry and dimensions to check fit, motion, and what a person could actually grab.

Model inputs: [static scene generator](../build_scene.py), [animation generator](../animate_opening.py), [scene measurements](../assets/validation.json).

## 1. Can the full leash fit?

I sampled the rounded 65.6 × 40.6 mm cavity on a vertical ray grid from the 12.2 mm floor to the 28.5 mm lid underside. For each column I subtracted the union of the shell, dust cover and all latch solids. The 0.5 mm and 0.25 mm grids both gave **38.3 cm³** of empty space before adding any textiles. That includes narrow gaps a 20 mm strip cannot occupy. The model has no battery, radio board or seal allowance.

| 2.2 m of 20 mm strap | Nominal strap volume | Share of model free space |
| --- | ---: | ---: |
| 0.7 mm thick, as modeled | 30.8 cm³ | 80% |
| 1.0 mm thick, sample available to buy | 44.0 cm³ | 115% |
| 1.2 mm thick, sensitivity check | 52.8 cm³ | 138% |

Volume = length × width × thickness. The 1 mm strap alone exceeds the measured space by 5.7 cm³ at nominal thickness. Even an empty rectangular box spanning the whole cavity would hold only 43.4 cm³. The 0.7 mm case clears the volume check but still needs room for bends, stitching, the handle and hand packing. Fabric compressibility needs a measurement under a closing force a person can repeat. The supplier lists its 20 × 1 mm polyamide at 12 g/m, giving 26.4 g for the grey strap alone. [Webbing specifications](https://www.extremtextil.de/en/webbing-polyamid-20mm/70103.GRAU)

## 2. Can a held leash pay out through this shell?

I intersected the evaluated closed tail and shell meshes. They cross. At x = 34 mm on the centreline, solid shell spans z = 10.8 to 28.3 mm. The tail passes through at z = 12 mm. The physical assembly needs a way to route the already-clipped tail outside. A closed slot can also keep the pod threaded on the loaded leash. Compare a rounded open-sided exit that lets the line peel completely free with a fabric flap that opens along one side. Check both against accidental side escape while packed.

I tracked the animated grey ribbon centreline before its thickness modifier. It measures 233.9 mm at frame 1, 186.3 mm at frame 47 and 153.6 mm at frame 120. The short, continuous sample changes length as its shape keys blend. It cannot tell us whether a fixed length of sewn webbing will pay out, jam or land clear of a leg.

## 3. Can the drawn latch open the lid?

The cam rises 4 mm over a 16 mm run. Its animated 3 mm slide can lift a follower on the straight ramp by 0.75 mm. The animation independently raises the sear 2.8 mm. Matching that stroke on this slope takes 11.2 mm of slide before allowing for slack or deflection. Actual pin clearance depends on catch engagement. Measure the minimum stroke needed to clear a loaded loop before choosing a slope or solenoid.

The lid and lower shell start clear. Their evaluated surfaces intersect in every animation frame from 34 through 120. A rigid copy of these parts cannot follow the drawn opening path. I tested alternative hinge locations below.

I rotated the evaluated rigid lid about six trial axes at z = 28.3 mm. I checked for shell surface intersections every degree from 0° through 108°, including the animation's overshoot. The current pivot at x = −30 mm first intersects at 3°. At x = −34.5 mm it first intersects at 32°. Moving the axis to the rear edge at x = −35 mm cleared all 109 sampled poses. This isolates a promising hinge position. The new axle, spring legs, tab, finger clearance and material flex still need a physical mock-up. A fabric flap is the comparison part.

## 4. How much fits as a single accordion stack?

I searched every grid-aligned position for one rectangular packet, 20 mm wide, with straight runs along the pod's long axis and semicircular returns. Each candidate had to clear the shell, cover and latch. The search allowed the packet to touch obstacles and omitted its seam and handle. Pitch is the centre-to-centre spacing between adjacent layers. The 0.25 mm grid gave these best lengths.

| Webbing thickness | Layer pitch | Best single packet | Folded layers |
| ---: | ---: | ---: | ---: |
| 0.7 mm | 2.6 mm, drawn in the cutaway | 0.22 m | 6 |
| 0.7 mm | 1.4 mm | 0.38 m | 12 |
| 0.7 mm | 0.7 mm, touching layers | 0.73 m | 23 |
| 1.0 mm | 1.4 mm | 0.35 m | 10 |
| 1.0 mm | 2.0 mm | 0.26 m | 8 |

For a packet of outside length L, thickness t, pitch p and n layers, the strip length in this model is n(L − p − t) + (n − 1)πp/2. I repeated the search at 0.5 mm resolution. The results changed by at most 25 mm. Rotated packets, irregular folds and multiple connected packets were outside this search. The gap to 2.2 m makes the next experiment a different storage layout. Squeezing the drawn folds closer together buys too little.

## 5. Does the harness take the load?

I checked the evaluated meshes of the snap, its gate and the dorsal ring. The top of the ring is at z = 10.65 mm. The bottom of the snap is at 10.85 mm and its gate is higher still. There is a 0.20 mm plane of daylight between them, so the snap and ring cannot be linked. One end of the hook centreline also falls 4.8 mm short of the nearest gate surface. The animation's fixed attachment check verifies position only.

Use a real sewn leash and a real gated snap on the intended harness ring for every prototype. Put the detachable carrier beside that path. On a torso fixture, remove the carrier while the deployed leash is under tension. The leash must stay attached, the gate must stay shut, and the handler must keep the same grip. Repeat with a half-deployed or jammed pack. Watch whether the housing tips, pinches the webbing or pulls on the snap gate. Treat a good bare-strap strength figure as a starting material property. The sewn handle, snap joint and harness need their own tests. BOKEN describes testing the snap and strap and, when construction differs, the handle joint. Its stated scope has exclusions for some integrated harnesses and extending leashes. [BOKEN's leash and harness test method](https://www.boken.or.jp/find_items/lifestyle_goods/pet-goods/pet_1/44728/)

## 6. Can a person acquire the handle before releasing the leash?

A vertical section through the closed loop and lid shows 1.55 mm between the two orange layers and 0.225 mm below the bottom layer. The upper face is 0.125 mm below the surrounding lid. The released loop's centreline perimeter is 86.1 mm. Even reshaped into a perfect circle, an inextensible loop that long fits at most a 27.4 mm diameter gauge, before subtracting strap thickness. A pinch tab and a walking handle are two different grips. Test whether the person can go from one to the other while keeping hold.

A rigid-body direction check also exposes a limit of the guides. For pull angle θ from the release axis, the axial component is F cos θ. At 60°, a snag still applies half its force along the cam. A nominal 90° side pull acquires half its force along the cam if the mount turns 30° toward it. These angles illustrate sensitivity. Actual harness rotation, friction and release force need measurement. A branch and a hand pulling the same loop in the same direction give the cam the same input. Raising the threshold also makes gloved use harder. Try shielding the pickup point before adjusting the spring.

## 7. Where else could the same 2.2 m go?

I reran the accordion calculation for a straight soft sleeve with no mechanism in the storage bay. At 160 mm of usable length and 20 mm of width, 1 mm webbing takes 14 layers. A 1.4 mm pitch gives a 19.2 mm stack. A 2 mm pitch gives 27 mm. These are packet dimensions before adding its seams, grip, retainer and room for a thumb. A long sleeve trades height for length on the dog's back. Make it in scrap fabric and check the actual harness footprint before designing a shell around it. Keep the full-length leash as the primary test. A short traffic lead changes what the owner can do on the walk.

## 8. What does the phone button give the handler?

I walked the three release arrangements through the same events. This is a state check. It makes no prediction about failure rates or how a dog will react.

| Event | App opens lid and frees the line | App exposes a grip with the folds retained separately | Hand opens fabric carrier by pulling the grip |
| --- | --- | --- | --- |
| Dog out of reach, valid or accidental command | Dog can trail the line. Handler has no grip. | Grip exposed. Handler still has no grip. | Line stays packed. |
| Dog alongside, gloved handler | Handler must find and secure the released handle. | Handler must take the grip and draw out the line. | Handler has the grip when payout starts. |
| Dead battery | Use the existing manual release. | Need an accessible manual grip or bypass with the lid shut. | Manual operation. |
| Branch captures the exposed grip | Line or housing can take the pull. | A strong enough snag can still draw out the line. | A strong enough snag can still draw out the line. |
| Handler drops the deployed handle | Loose attached lead. | Loose attached lead. | Loose attached lead. |

The app experiment is whether it helps someone with limited reach or dexterity acquire the grip when the dog is alongside. Someone trying to recover a dog that evades a hand might want a longer end to pick up at a distance. Exposing only a grip gives up that reach. Freeing the whole line restores the trailing-line hazard that motivated the product. Ask owners which situation they actually face before choosing the remote behavior. A second retainer adds another possible jam. Use a hand-operated stand-in for the solenoid to compare the three arrangements before building the electronics.

## 9. Where is the handler's finger when the spring lid opens?

The rear-edge hinge cleared the housing in experiment 3. I then parked a 12 mm diameter spherical gauge above the pulled handle, at x = 26, y = 0, z = 38.5 mm. It starts 0.5 mm above the surrounding lid height. At each 1° step I measured the distance from its centre to the evaluated lid surface. The lid reaches the gauge at 1° and intersects it through 14°. Even with the gauge centred 3 mm beyond the front of the shell (x = 38), it intersects at 3° through 11°. At x = 41 it clears the sampled sweep.

This tests a hand that pauses as the latch trips. A moving, soft finger will behave differently, and the model gives no impact force. If the spring lid survives the sleeve comparison, use a soft finger surrogate during pickup and test a flap that peels away with the hand. Start with the slowest plausible withdrawal. An empty-lid opening test misses this contact.

## Bench experiments to run next

These are proposed trials. The desk work above used digital geometry throughout.

1. **Pack a real leash and get it into a real hand.** Use the same 2.2 m sewn lead in a scrap-fabric sleeve and a mock rigid carrier. Include the doubled stitching and a handle an owner already likes. Compare both with that person taking their usual leash from a pocket and clipping it to the same ring. Use a harness on a padded stand at the dog's shoulder height. Have five handlers try each arrangement three times, change the order across handlers, then repeat with wet winter gloves. Start with hands by their sides. Stop timing once they hold their walking grip and the tether can take tension. Record missed grabs, grip changes, drops and the loose length before grip. Time repacking the wet lead separately. Advance the carrier that gives a repeatable advantage over the owner's ordinary routine. Abandon the current enclosure size if closing it needs careful compression or traps the seam.

2. **Try to catch the pod on purpose.** Compare the recessed loop, the 14 mm exposed rear release tab, and a fabric carrier with a covered edge a thumb can peel back. Pull a padded harness form past a smooth dowel and a forked branch substitute in both directions, from the side, and with the mount free to twist. Repeat with slack and taut harness straps and with the lid partly seated. Measure peak force at the fixture, pod rotation, accidental openings and longest exposed line. Repeatable capture deserves a geometry change even if the latch stays closed. A strong closed latch can keep the entire harness tethered to the obstacle. Keep snag, jam, drop and load trials on the fixture.

3. **Try to defeat the leash attachment.** Use the actual handle, sewn joints, snap and harness. Put load cells at the dorsal ring and carrier mount. Record both while drawing the last fold, with a fold jammed, and after full payout with the carrier removed. Look for a loaded housing, a gate pressed by an edge, webbing cuts, or any loss of connection. Stop on the first such event. Repeat after wet grit, dried mud and deliberate mispacking, including a twisted fold and a seam in the exit. Have a test lab set finished-assembly loads for the intended dog size and use before making a strength claim.

4. **Check what the dog would wear.** Weigh the complete wet and dry assembly. Fit it to a curved padded form in the smallest and largest intended harness sizes. Compare the bare harness, a mass-matched soft packet and the loaded prototype. Rock and roll each form, mark the mount's starting position, and map pressure at the shell edges, clips and under the dorsal strap. Sweep a tuft of loose fibre past the hinge and closing edge. Revise any mount that rotates into the shoulder, admits hair to the pinch point, blocks the normal ring or needs tighter harness straps to stay put. A veterinarian or qualified canine rehabilitation professional can then assess fit and movement during a supervised, hand-leashed walk. A fixture cannot establish canine comfort. [Peham and colleagues' harness pressure study](https://www.sciencedirect.com/science/article/pii/S1090023313004681)

5. **Give the app one specific job to prove.** Compare the best manual grip against a mock button that exposes only the grip. Include handlers for whom the current pull is difficult. Test the same pickup from beside the stand and from one step away. When the grip is untouched, invert and shake the loaded carrier over a marked grid. Record exposed length, ground contact and any webbing in the leg space. Move a padded paw through a walking cycle beside the fixture during partial payout and check whether it can enter the handle or a loose fold. Try a double press, a delayed command after repacking, a disconnected phone and a dead battery. A useful button reduces missed pickups or time to a held lead while the spare length stays packed until drawn. If it only opens the lid faster, keep the manual prototype.

**First build:** a harness on a stand, a normal sewn 2.2 m lead, and a soft sleeve that lets the line peel out while the handler keeps hold. This one mock-up can disprove the storage, grip and repacking assumptions before anyone buys a solenoid.

## Reproduce the geometry checks

From the repository root, run the [Blender measurement script](check_storage_and_hinge.py). It prints the cavity volume, single-packet search and hinge sweep. The Blender file stays on disk untouched.

```sh
blender -b wearable-leash-pod/assets/wearable-leash-pod.blend --python-exit-code 1 -P wearable-leash-pod/notes/check_storage_and_hinge.py
```

## 10. Can the whole leash pay out while the handler keeps hold?

The [sleeve pull experiment](../experiments/sleeve-pull/README.md) tests a force-limited pull on the full 2.2 m of webbing. The straight pull cleared every pack tested. A lateral pull stalled with a twisted pack, and a fully open side spilled several folds together. The [replay](../experiments/sleeve-pull/replay.html) follows the solver's measured coordinates.
