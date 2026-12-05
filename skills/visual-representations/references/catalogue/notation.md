# Notation systems

Symbolic codes that write down sound, movement, language or play.

26 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** code reference chart, musical score, phonetic chart, piano roll, pictogram, tablature
- **Specialist:** blissymbolics chart, braille music, care symbol chart, dance notation, fingerprint classification chart, graphic score, interlinear gloss, jianpu notation, military symbology, roman numeral analysis, sign language notation, tone contour diagram, traffic sign, vowel quadrilateral
- **Precedent:** cuneiform tablet, gongche notation, heraldry, hieroglyphic sign list, knotted cord record, neume notation

---

### code reference chart

**Tier:** core · **Data shape:** symbolic code / language · **Task:** read off a value, identify / classify
**Also called:** morse code chart, semaphore chart, signal flag chart, manual alphabet chart, braille chart, sign chart

**Encodes.** A lookup chart from one symbol system to another: Morse code, semaphore, signal flags, manual alphabets, braille cells, each beside the letter or meaning it encodes.

**Use when.** A student is learning or comparing encodings, teaching information theory (Morse's short codes for frequent letters), or making an accessible reference. Good for maker and escape-room activities where students decode messages.

**Avoid when.** The point is the structure of the code rather than lookup (use a tree diagram for Morse's binary tree).

**Visual grammar.** Grid of symbol-meaning pairs; consistent order (alphabetical); clear symbol rendering.

**Interactions.** Type text and see it encoded; play Morse audio; quiz mode.

**Build notes.** A CSS grid generated from a mapping table; Web Audio for Morse beeps.

**Neighbors.** table [grids-tables]: general lookup · phonetic chart: sounds to symbols · cipher wheel [instruments]: encoding by rotation · pictogram: symbols for meanings

**Corpus examples.** [Fuzzy morse code on the eye chart](https://api.openverse.org/v1/images/788a20d8-1a48-403d-aab9-bb73b20a6e19/thumb/); [International flag and morse code](https://api.openverse.org/v1/images/ea434bc0-1608-443b-a245-74cc6a1c5710/thumb/); [Morsechart.bjk](https://api.openverse.org/v1/images/ab7ab088-268f-4959-868d-e47f9758a079/thumb/) (32 corpus records)

---

### musical score

**Tier:** core · **Data shape:** symbolic code / language, events in time · **Task:** record / transcribe, read off a value
**Also called:** musical notation

**Encodes.** Music in staff notation: pitch by vertical position on five lines, duration by note shape, with time running left to right, plus clefs, key and time signatures, dynamics and articulation; several staves stack for parts played together.

**Use when.** A music student is reading, writing, analysing or transcribing music; a music cognition student is studying how notation relates to what is heard; a student wants to connect sound and symbol.

**Avoid when.** The audience cannot read staff notation and needs only pitch and timing (use a piano roll); guitar fingering matters (use tablature).

**Visual grammar.** Staves, clefs, key and time signatures; bar lines; notes and rests; systems for simultaneous parts; standard engraving spacing.

**Interactions.** Play back with a moving cursor; click a note to hear it; transpose; highlight one part; slow tempo.

**Build notes.** abcjs renders and plays ABC notation; VexFlow for programmatic engraving; OpenSheetMusicDisplay renders MusicXML; Verovio for MEI.

**Neighbors.** piano roll: pitch and time without notation literacy · tablature: fingering for fretted instruments · graphic score: non-standard notation · roman numeral analysis: harmonic analysis

**Corpus examples.** [Tibetan MS 42, leaves from a musical score](https://iiif.wellcomecollection.org/image/L0032693/full/600,/0/default.jpg); [Indian musical instruments; percussion, string and wind, and a musical score for a snake-charming melody. Colo](https://iiif.wellcomecollection.org/image/V0040434/full/600,/0/default.jpg); [A variety of musical instruments; percussion, string and wind, and a musical score. Coloured etching.](https://api.europeana.eu/thumbnail/v2/url.json?uri=https%3A%2F%2Fiiif.wellcomecollection.org%2Fimage%2FV0040434.jpg%2Ffull%2F500%2C%2F0%2Fdefault.jpg&type=IMAGE) (373 corpus records)

---

### phonetic chart

**Tier:** core · **Data shape:** symbolic code / language, classification · **Task:** identify / classify

**Encodes.** Speech sounds arranged by how they are produced: the IPA consonant chart by place (columns) and manner (rows) of articulation, with voicing in pairs.

**Use when.** A linguistics, speech science, or language-learning student is learning to transcribe or produce sounds. Useful for language learners identifying sounds their native language lacks.

**Avoid when.** Vowels are the focus (use a vowel quadrilateral). Symbols look like Latin letters but sound different; warn learners.

**Visual grammar.** Places of articulation across; manners down; voiceless left and voiced right in each cell; shaded impossible articulations. Group voiced and voiceless pairs consistently.

**Interactions.** Click a symbol to hear it; filter by a language's inventory; link to an articulation diagram. Record and compare your pronunciation.

**Build notes.** HTML table; audio from open IPA resources.

**Neighbors.** vowel quadrilateral: vowels by tongue position · periodic table [grids-tables]: grid ordered by two properties · code reference chart: symbol lookup

**Corpus examples.** [The International Phonetic Alphabet (2015 version) (cropped) (only pulmonic consonants)](https://api.openverse.org/v1/images/e2c37064-a636-4fc5-80eb-5b5083390070/thumb/); [International Phonetic Alphabet translated into basque Aire-etorriaz ekoizten diren Kontsonanteak](https://api.openverse.org/v1/images/16d4eff8-989b-4dc0-abe7-d12ba8a812e7/thumb/); [International Phonetic Alphabet translated into basque KONTSONANTEAK - Aire-etorririk gabe ekoiztuak](https://api.openverse.org/v1/images/44eee79c-79fc-4bea-b711-60d24177205e/thumb/) (23 corpus records)

---

### piano roll

**Tier:** core · **Data shape:** symbolic code / language, events in time · **Task:** read off a value

**Encodes.** Notes as horizontal bars on a grid where vertical position is pitch (with a keyboard at the side) and horizontal position and length are time; the standard view in digital audio software.

**Use when.** A student without notation skills is composing, visualising a melody's contour, analysing MIDI data, or a music cognition student is studying pitch and timing. Also useful for teaching music to students with no notation background, or for analysing performances from MIDI keyboards.

**Avoid when.** The audience reads notation and needs dynamics and articulation (use a musical score).

**Visual grammar.** Pitch axis with a keyboard; time grid with bars and beats; note bars coloured by velocity or voice; playhead.

**Interactions.** Play back with a moving playhead; draw and drag notes; quantise; solo a track.

**Build notes.** Tone.js for sound, @tonejs/midi to parse MIDI, canvas or SVG for the grid; html-midi-player has a piano-roll visualiser.

**Neighbors.** musical score: conventional notation · spectrogram [instruments]: frequencies from recorded audio · timing chart [time-sequence]: states over time

**Corpus examples.** [Piano roll wallpaper, toilet, Ace Hotel, P_2.JPG](https://api.openverse.org/v1/images/eaa1940a-d4d9-4948-b8de-dba795a77051/thumb/); [Piano roll wallpaper, toilet, Ace Hotel, Portland, OR, USA2.JPG](https://api.openverse.org/v1/images/1b7598ac-17b9-4ba2-8b8d-250ab69cee5b/thumb/); [Piano roll wallpaper, toilet, Ace Hotel, Portland, OR, USA3.JPG](https://api.openverse.org/v1/images/112c7aa2-dffb-4922-b74a-ee81c3240be7/thumb/) (19 corpus records)

---

### pictogram

**Tier:** core · **Data shape:** symbolic code / language · **Task:** identify / classify
**Also called:** pictograms

**Encodes.** A simplified icon standing for an object, action or concept (toilet, exit, recycle), readable across languages.

**Use when.** A student is designing signs, interfaces, posters or accessible materials, or studying visual communication. Good for HCI students testing icon comprehension with users.

**Avoid when.** Abstract concepts lack a clear image; quantities are shown (use an isotype pictogram chart). Cultural differences affect recognition; test with the target audience.

**Visual grammar.** Simple shapes; consistent style and stroke; no unnecessary detail; a label where ambiguity is possible.

**Interactions.** Icons as buttons with tooltips; let students design and test icons for recognisability. A/B test icon variants with peers.

**Build notes.** SVG icon sets (Material Symbols, Phosphor, The Noun Project).

**Neighbors.** isotype pictogram chart [proportion-flow]: icons for quantities · traffic sign: regulated pictograms · blissymbolics chart: composable meaning symbols

**Corpus examples.** [Twitterpocapyse Approved JPGs Twitterpocalyspe Meme Frenzy Playlist ItsACityOfApes The Ape News Pictogram Serv](https://archive.org/download/twitterpocapyse-approved-jpg-1/__ia_thumb.jpg); [Twitterpocalyspe Channel Idents Twitterpocalyspe Meme Frenzy Playlist Its ACity Of Apes The Ape News Pictogram](https://archive.org/download/twitterpocalyspe-channel-idents-twitterpocalyspe-meme-frenzy-playlist-its-acity-/__ia_thumb.jpg); [MTRCB RATINGS OSB DOG LOGO PICTOGRAM](https://archive.org/download/mtrcb-ratings-osb-dog-logo-pictogram/__ia_thumb.jpg) (39 corpus records)

---

### tablature

**Tier:** core · **Data shape:** symbolic code / language · **Task:** read off a value, make or assemble

**Encodes.** Music for fretted instruments as lines for strings with numbers for frets, telling the player where to put fingers rather than which pitch sounds; rhythm is often shown above.

**Use when.** A student is learning or sharing guitar, bass or ukulele parts, or explaining how fingering maps to sound. Effective for self-taught musicians bridging into theory, since fret numbers map directly to finger positions.

**Avoid when.** The instrument is not fretted; rhythm must be exact and the reader can read staff notation (use a musical score, often with tab beneath).

**Visual grammar.** Six (or four) lines labelled with string names; fret numbers on lines; technique symbols (h, p, /); rhythm stems optional.

**Interactions.** Play back with a cursor; show a fretboard view that lights up positions; loop a section.

**Build notes.** alphaTab renders and plays tabs from Guitar Pro or alphaTex; VexFlow supports tab staves.

**Neighbors.** musical score: pitch notation · piano roll: pitch and time grid · knitting chart [craft]: instructions as a grid of symbols

**Corpus examples.** [Guitar tablature sample](https://api.openverse.org/v1/images/4e28595f-164f-4075-ae41-227517c99fe7/thumb/); [Grand Staff - Guitar Staff and Tablature](https://api.openverse.org/v1/images/c58b1b7d-b218-46ea-a5b0-28becde4e190/thumb/); [Tablature gamme do majeur guitare](https://api.openverse.org/v1/images/82a6822b-77e2-4a84-9ee6-ca8e423041e1/thumb/) (3 corpus records)

---

### blissymbolics chart

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** read off a value

**Encodes.** A semantic writing system where meanings are composed from simple graphic elements (heart for feeling, ear for hearing), used in augmentative and alternative communication.

**Use when.** A student is studying AAC, accessible communication, or how pictographic systems compose meaning. Good for UX and accessibility courses designing communication aids.

**Avoid when.** General-purpose writing is needed. Not a universal language; requires learning.

**Visual grammar.** Symbols in a grid with words beneath; colour coding by part of speech. Use consistent symbol sizes with text labels.

**Interactions.** Tap symbols to compose and speak a sentence. Compose new meanings from existing symbols.

**Build notes.** Blissymbol sets are available from Blissymbolics Communication International; Web Speech API for output.

**Neighbors.** pictogram: single-meaning icons · hieroglyphic sign list: historic sign systems · code reference chart: encodings · isotype pictogram chart [proportion-flow]: icons for quantities

**Corpus examples.** [Blissymbolics](https://api.openverse.org/v1/images/ef9ce942-8c1d-44e9-8cb4-55553e1fe7bb/thumb/); [Blissymbolics-white](https://api.openverse.org/v1/images/7bd1f9c7-9783-42cc-81a7-affdabf02537/thumb/) (1 corpus records)

---

### braille music

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** read off a value

**Encodes.** Musical notation in six-dot braille cells: each cell encodes pitch and rhythm, with signs for octave, chords and dynamics, read by touch.

**Use when.** A student is learning about accessible notation, designing for blind musicians, or comparing linear and two-dimensional notations. Valuable in courses on accessibility and universal design.

**Avoid when.** Sighted readers need a visual score. Sighted rendering of dots is for learning only; actual use is tactile.

**Visual grammar.** Braille cells in lines; bar separations; rendered dots for sighted learners. Group cells by measure with clear separation.

**Interactions.** Hover a cell to show its meaning and the equivalent staff note. Convert a short melody from staff to braille and back.

**Build notes.** Translation via tools such as Lime Aloud or MuseScore braille exports; render dots in SVG.

**Neighbors.** code reference chart: braille letters · musical score: visual notation · jianpu notation: linear numeric notation

**Corpus examples.** [Fragmento musical en notación convencional y braille](https://api.openverse.org/v1/images/52a89dcd-5c90-49ba-b8a9-e3830e4ff1a4/thumb/); [The Braille Music Box in Midtown Park with Uptown Charlotte in the background](https://api.openverse.org/v1/images/a2153478-27e2-482c-a5ea-22c01fd0510d/thumb/); [File:Braille music.jpg](https://api.openverse.org/v1/images/3419cdcf-2f33-43d9-9762-87023cbe7a23/thumb/) (2 corpus records)

---

### care symbol chart

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** identify / classify

**Encodes.** Standard laundry and textile care symbols (wash tub, triangle, square, iron, circle) with modifiers for temperature and restrictions.

**Use when.** A student is designing labels, studying symbol systems, or explaining how a small grammar of shapes and modifiers encodes instructions. Good for design courses analysing how users interpret symbols.

**Avoid when.** A long explanation is needed. Symbols vary by region; check the standard.

**Visual grammar.** Base shapes for process; dots for temperature; crosses for prohibition; bars for gentleness. Keep line weights consistent.

**Interactions.** Build a label by choosing options; decode a label. Test recognition with a quiz.

**Build notes.** SVG icon set; GINETEX defines the standard.

**Neighbors.** traffic sign: regulated signs · pictogram: icons · code reference chart: symbol lookup

**Corpus examples.** none with a public image (2 corpus records)

---

### dance notation

**Tier:** specialist · **Data shape:** symbolic code / language, events in time · **Task:** record / transcribe
**Also called:** dancewriting, eshkol-wachman notation

**Encodes.** Human movement written as symbols: Labanotation uses a vertical staff with columns for body parts and symbol shapes for direction and duration; Eshkol-Wachman uses spherical coordinates; DanceWriting uses stick figures.

**Use when.** A dance, kinesiology or human-movement student is recording choreography, analysing movement, or as precedent for encoding body movement over time. Also useful for movement analysis in physical therapy or sports science.

**Avoid when.** Video or motion capture is available and the audience cannot read the notation.

**Visual grammar.** A time axis (vertical in Labanotation); columns for body parts; symbols for direction, level and duration.

**Interactions.** A linked animated figure that performs the notation; step through.

**Build notes.** No mainstream library; SVG symbols plus a 3D figure (Three.js) for playback.

**Neighbors.** sign language notation: hand and body notation · musical score: time-based notation · timing chart [time-sequence]: parallel lanes over time

**Corpus examples.** [Dancewriting](https://api.openverse.org/v1/images/6be746df-7bcb-47e9-afb6-5a2ad5c742a7/thumb/); [Dancewriting 001](https://api.openverse.org/v1/images/0dc2fc02-325a-46f7-903c-04cdea43db4a/thumb/); [Israel Map - Eshkol Regional Council Zoomin](https://api.openverse.org/v1/images/cae22963-3869-4176-a1b4-ec62d48c4430/thumb/) (8 corpus records)

---

### fingerprint classification chart

**Tier:** specialist · **Data shape:** classification · **Task:** identify / classify

**Encodes.** Fingerprint patterns (arches, loops, whorls and their subtypes) with defining features such as cores and deltas, used to classify prints.

**Use when.** A forensic science student is learning print classification, or as an example of classifying by visual features. Good for courses discussing reliability and bias in forensic evidence.

**Avoid when.** Biometric matching algorithms are the topic. Classification is not identification; discuss error rates.

**Visual grammar.** Example prints by class; arrows to cores and deltas; class names. Show clear examples of each class with features marked.

**Interactions.** Classify a sample print; hover features. Classification quiz with feedback.

**Build notes.** Images with SVG overlays. Use public datasets such as NIST special databases for examples.

**Neighbors.** identification plate [pictorial]: visual identification · classification chart [grids-tables]: categories · decision tree [node-link]: classification by questions

**Corpus examples.** [Classification of fingerprints](https://api.openverse.org/v1/images/673b1958-4555-449a-b0b4-0a48a5498670/thumb/) (11 corpus records)

---

### graphic score

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** explain a mechanism
**Also called:** text score

**Encodes.** Music written with non-standard graphics (shapes, lines, colours, text instructions) that suggest sound and gesture rather than prescribe exact pitches; text scores give only verbal instructions.

**Use when.** A music, art or education student is composing experimental music, teaching listening and improvisation, or representing sound for people who do not read notation. Good for creative projects where students represent data or emotions as sound, connecting art and science.

**Avoid when.** Exact reproduction is required (use a musical score).

**Visual grammar.** Time usually left to right; a legend or performance notes; shapes mapped to qualities such as pitch height, density or loudness. Include a legend that maps visual features to sound qualities.

**Interactions.** A playhead scrolling over the graphic; map shapes to synthesiser sounds; let students draw scores and hear them.

**Build notes.** Canvas drawing with Tone.js mapping shapes to sounds.

**Neighbors.** musical score: standard notation · piano roll: precise pitch-time grid · spectrogram [instruments]: sound drawn from audio

**Corpus examples.** [POINTS page-2 GRAPHIC SCORE (1981) fot. Barbara Szeremeta-1](https://api.openverse.org/v1/images/7ed98520-c95a-4983-a669-4c4ce8a36961/thumb/); [Just two girls out on the town in Santa Cruz, watching a live performance of Raven Chacon’s graphic score Amer](https://api.openverse.org/v1/images/36a54621-552e-4bb4-85e2-4992f6740e9c/thumb/); [Graphic Score by Cheryl Leonard](https://api.openverse.org/v1/images/69fd8f8b-b88c-475c-8b8c-79a7c3694599/thumb/) (24 corpus records)

---

### interlinear gloss

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** explain a mechanism

**Encodes.** A sentence in one language with word-by-word (morpheme-by-morpheme) glosses aligned beneath, then a free translation, following the Leipzig Glossing Rules.

**Use when.** A linguistics or language student is analysing grammar, or comparing how languages structure a sentence. Good for students learning a language by analysing real sentences.

**Avoid when.** Only meaning matters (give a translation). Abbreviations confuse beginners; provide a glossary.

**Visual grammar.** Three aligned lines: original, gloss, translation; morpheme breaks with hyphens; grammatical labels in small caps. Align morphemes precisely using fixed columns.

**Interactions.** Hover a morpheme to highlight its gloss; toggle lines. Click a gloss abbreviation for its meaning.

**Build notes.** HTML with aligned inline-block columns. Leipzig.js renders glosses automatically.

**Neighbors.** syntax tree [node-link]: sentence structure · canon table [time-sequence]: aligning parallel texts · table [grids-tables]: word alignment as a grid

**Corpus examples.** [<div class='fn'> <p>SALOMONIS Liber Sapientiæ; with marginal notes from the commentary of Rabanus Maurus, and ](https://api.openverse.org/v1/images/3ff5dc9a-9f53-4288-a9e3-3004f5c3cadd/thumb/); [Illuminated Manuscript, Gloss on The lamentations of Jeremiah, Walters Manuscript W.30, fol. 3v](https://api.openverse.org/v1/images/fa800e43-f924-40d0-82ae-a37941199135/thumb/); [Illuminated Manuscript, Gloss on The lamentations of Jeremiah, Original binding, Walters Manuscript W.30, Lowe](https://api.openverse.org/v1/images/10d8cb5e-d760-48a8-9b37-f76ff3960907/thumb/) (15 corpus records)

---

### jianpu notation

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** read off a value
**Also called:** tonic sol-fa, shape-note notation

**Encodes.** Numbered musical notation: scale degrees as digits 1 to 7, dots above or below for octave, and lines for rhythm; tonic sol-fa and shape-note systems use syllables or note-head shapes for degrees.

**Use when.** A student is learning to sing or play by scale degree, teaching music in contexts where these systems are standard (China, singing traditions), or comparing notation systems. Good for students learning songs quickly without full notation training.

**Avoid when.** Complex polyphony or orchestral parts are needed (use a musical score).

**Visual grammar.** Digits for degrees; octave dots; underlines for subdivisions; bar lines; key stated (1 = D).

**Interactions.** Play back; toggle between jianpu and staff notation for the same melody.

**Build notes.** Plain HTML text with styling or a small renderer; abcjs for the staff version.

**Neighbors.** musical score: staff notation · gongche notation: older Chinese notation · piano roll: pitch-time grid

**Corpus examples.** [Luoyang Chun-vocal score-jianpu](https://api.openverse.org/v1/images/0799d542-e87b-45ec-be49-c0c6fc8c4b2f/thumb/); [Jianpu Technology Inc. Logo](https://api.openverse.org/v1/images/8ba30f3b-7223-46bc-be12-ce533d5e2cfd/thumb/); [tonic sol-fa- something for the rest of us](https://api.openverse.org/v1/images/8be028d0-bf3e-46ca-9469-033c0e6a18fa/thumb/) (14 corpus records)

---

### military symbology

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** identify / classify

**Encodes.** Standard symbols for military units and equipment (NATO APP-6, MIL-STD-2525): frame shape for friend or hostile, inner icons for unit type, modifiers for size.

**Use when.** A history or security studies student is reading battle maps, or as precedent for a compositional symbol system. Also a model for designing compositional icon systems for other domains.

**Avoid when.** General audiences need plain labels. Standards are detailed; teaching versions should use a subset.

**Visual grammar.** Frame shapes and colours by affiliation; icon in the frame; size marks above. Use the standard frame shapes and colours.

**Interactions.** Compose a symbol from options and see its meaning. Hover to read symbol meaning.

**Build notes.** milsymbol.js generates symbols. milsymbol.js uses SIDC codes.

**Neighbors.** battle plan map [maps]: symbols on a map · pictogram: general icons · traffic sign: regulated symbol system

**Corpus examples.** [Military Symbology Guide](https://api.openverse.org/v1/images/281af44e-398a-4502-93c2-28c93be3d972/thumb/); [Military Symbol - Neutral Unit (Bichrome 1.05x1.05 Frame)- CBRN - Chemical Weapons (NATO APP-6 hybrid)](https://api.openverse.org/v1/images/e7323697-a690-4556-856e-8c309dee9a8c/thumb/); [Military Symbol - Hostile Unit (Monochrome Dark Diamond Frame)- CBRN - Chemical Weapons (NATO APP-6 hybrid)](https://api.openverse.org/v1/images/773264b3-0f4b-4c1c-a344-17f62ce24c1a/thumb/) (20 corpus records)

---

### roman numeral analysis

**Tier:** specialist · **Data shape:** symbolic code / language, hierarchy · **Task:** explain a mechanism
**Also called:** schenkerian graph

**Encodes.** Harmonic analysis written beneath a score, labelling each chord by its scale degree in Roman numerals (I, IV, V7) relative to the key; Schenkerian graphs reduce music to its structural notes across levels.

**Use when.** A music theory student is analysing harmony, cadences or form. Helps songwriting students recognise common progressions in pop music (I-V-vi-IV).

**Avoid when.** The audience needs to hear rather than analyse (use playback with a score). Different textbooks use different conventions for minor keys and inversions; state yours.

**Visual grammar.** Roman numerals aligned under chords; key labels; inversion figures; cadences marked. Align numerals precisely under chord changes.

**Interactions.** Click a numeral to hear the chord; colour chords by function (tonic, predominant, dominant).

**Build notes.** music21 in Python analyses and annotates scores; render with Verovio or OpenSheetMusicDisplay. music21 can generate analyses for many pieces.

**Neighbors.** musical score: the music itself · syntax tree [node-link]: hierarchical structure analysis · tree diagram [node-link]: hierarchical reduction

**Corpus examples.** [Roman Numeral Analysis - Inversion notation](https://api.openverse.org/v1/images/f115395e-0e20-4e88-a17f-891a1d4ba3d3/thumb/); [Roman numeral analysis of the major scale](https://api.openverse.org/v1/images/cca45694-2bbf-494b-8e27-242297d709d5/thumb/); [Roman numeral analysis major, natural minor, harmonic minor, melodic minor](https://api.openverse.org/v1/images/d07594b9-2875-4ad7-9799-1a12c68b0f14/thumb/) (9 corpus records)

---

### sign language notation

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** record / transcribe

**Encodes.** Signs written as symbols for handshape, location, movement and facial expression (SignWriting, HamNoSys), allowing sign languages to be recorded.

**Use when.** A linguistics or Deaf studies student is analysing sign language structure or studying writing systems. Useful for linguistics students exploring how signed languages encode grammar spatially.

**Avoid when.** Learning to sign, where video is better. Different notations are not interchangeable; state which is used.

**Visual grammar.** Handshape symbols, contact and movement marks, arranged in a spatial cluster per sign (SignWriting) or linearly (HamNoSys). Show symbols large with key legends.

**Interactions.** Hover parts of a sign to see what each symbol encodes; link to video.

**Build notes.** SignWriting fonts and the sutton-signwriting JS libraries. SignWriting fonts render glyphs from codes.

**Neighbors.** dance notation: body movement · code reference chart: manual alphabets · phonetic chart: spoken sounds

**Corpus examples.** none with a public image (1 corpus records)

---

### tone contour diagram

**Tier:** specialist · **Data shape:** symbolic code / language, change over time · **Task:** read off a value

**Encodes.** The pitch movement of tones in a tonal language (rising, falling, dipping) on a five-level scale, as lines or Chao tone letters.

**Use when.** A student is learning Mandarin, Cantonese, Vietnamese or another tonal language, or studying prosody and intonation. Also helps speech therapy or music students relate speech pitch to musical pitch.

**Avoid when.** Pitch is not linguistically contrastive. Tones vary with context (tone sandhi); show examples.

**Visual grammar.** Five pitch levels; time left to right; one contour per tone; tone numbers and example syllables. Use consistent colours per tone across lessons.

**Interactions.** Play each tone; record your voice and overlay its pitch track. Practice mode comparing the learner's pitch to the target.

**Build notes.** SVG lines; pitch tracking with Web Audio (pitchy library).

**Neighbors.** line chart [axis-plots]: general contour · neume notation: melodic contour in chant · phonetic chart: sounds · piano roll: pitch over time

**Corpus examples.** [Mandarin tone contours (Beijing standard)](https://api.openverse.org/v1/images/423e70c4-b8fb-40fc-9c18-c5404cf2e677/thumb/); [Mandarin tone contours (Taipei standard)](https://api.openverse.org/v1/images/4938f8a7-2471-4f3c-aaca-eaa435b61974/thumb/) (2 corpus records)

---

### traffic sign

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** read off a value

**Encodes.** Regulated road signs where shape and colour encode category (triangle for warning, circle for order, rectangle for information) and pictograms the specific meaning.

**Use when.** A student is studying signage design, semiotics, or comparing national sign systems. Good for HCI and design courses analysing affordances and comprehension at speed.

**Avoid when.** Complex information needs text. Signs differ by country (Vienna Convention vs MUTCD); compare explicitly.

**Visual grammar.** Shape-colour codes; simple pictograms; consistent stroke weights. Use standard shapes and colours with high contrast.

**Interactions.** Sort signs by category; quiz; compare countries. Quiz recognition time to discuss design effectiveness.

**Build notes.** Wikimedia Commons has full SVG sets. Wikimedia SVGs are free to reuse.

**Neighbors.** pictogram: icons in general · wayfinding system [interface-patterns]: navigation signage · care symbol chart: another regulated system

**Corpus examples.** [Puutataloalue. Maantiellä pari ihmistä. Tasoristeys-liikennemerkki oikealla.](https://api.finna.fi/Cover/Show?source=Solr&id=tmk.161023425307300&index=0&size=medium); [Mikkeli. Kaihunharju. Mustavalkea postikortti.](https://api.finna.fi/Cover/Show?source=Solr&id=mkm.166867591098100&index=0&size=medium); [Kaupunkitalo, Rantakatu ja Vakka-Suomenkatu; katukuva](https://api.finna.fi/Cover/Show?source=Solr&id=tmk.160997137567900&index=0&size=medium) (17 corpus records)

---

### vowel quadrilateral

**Tier:** specialist · **Data shape:** symbolic code / language, physical structure / layout · **Task:** explain a mechanism
**Also called:** articulation diagram

**Encodes.** Vowels placed in a trapezoid representing tongue position in the mouth: height (close to open) vertically and backness (front to back) horizontally; articulation diagrams show the vocal tract in cross-section.

**Use when.** A linguistics or language student is learning vowel production, comparing accents, or plotting formant measurements. Good for comparing accents, such as American and British English vowels.

**Avoid when.** Consonants are the topic (use a phonetic chart). Positions are idealised; real speakers vary.

**Visual grammar.** Trapezoid with labelled axes; vowel symbols at positions; rounded and unrounded pairs; arrows for diphthongs. Mark rounded vowels distinctly.

**Interactions.** Click to hear vowels; plot your own recorded formants (F1, F2) onto the chart. Animate a diphthong as a moving point.

**Build notes.** SVG; formant extraction via Praat or Meyda in the browser.

**Neighbors.** phonetic chart: consonants · scatterplot [axis-plots]: formant plots · cross-section [drawings]: vocal tract anatomy

**Corpus examples.** [Vowel quadrilateral (IPA 1949)](https://api.openverse.org/v1/images/9c891c98-b3fe-4871-b12b-4be4cc4379c7/thumb/); [File:Vowel quadrilateral (IPA 1949).png](https://api.openverse.org/v1/images/f0808ce5-8534-4df0-aa03-8752249afce2/thumb/); [Garratt articulated steam locomotive -- concept diagram](https://api.openverse.org/v1/images/23841cd2-534a-4d46-8e40-c71856f4f819/thumb/) (20 corpus records)

---

### cuneiform tablet

**Tier:** precedent · **Data shape:** symbolic code / language · **Task:** record / transcribe

**Encodes.** Wedge-shaped impressions in clay recording Sumerian, Akkadian and other languages, including accounts, laws, letters and mathematics in grids and columns.

**Use when.** As precedent: a history or archaeology student is studying early writing and record-keeping, or how tables and accounting emerged. Good for math history lessons on Babylonian base-60 numbers.

**Avoid when.** A modern representation is needed. Translations are scholarly interpretations; cite sources.

**Visual grammar.** Lines or ruled cells of wedge signs; obverse and reverse; transliteration alongside in editions. Show tablet images beside transliteration.

**Interactions.** Hover signs to show transliteration and translation; rotate a 3D scan. Convert base-60 numbers on a tablet to decimal.

**Build notes.** CDLI provides images and transliterations; Three.js for 3D scans.

**Neighbors.** hieroglyphic sign list: Egyptian signs · ledger [grids-tables]: accounts · table [grids-tables]: ruled records · code reference chart: sign lookup

**Corpus examples.** [<div class='fn'> Proto-Cuneiform tablet: administrative account of barley distribution with cylinder seal impr](https://api.openverse.org/v1/images/c8116b7b-91c0-4072-b7d9-52da77905a62/thumb/); [<div class='fn'> Cuneiform tablet: administrative account with entries concerning malt and barley groats</div>](https://api.openverse.org/v1/images/aa79244b-ca64-4f7c-9433-6e64076928ba/thumb/); [<div class='fn'> Cuneiform tablet: caravan account</div>](https://api.openverse.org/v1/images/34f3b4f2-fb63-47b8-add9-ff81bdaa6f94/thumb/) (230 corpus records)

---

### gongche notation

**Tier:** precedent · **Data shape:** symbolic code / language · **Task:** read off a value

**Encodes.** A traditional Chinese musical notation using characters for pitches, written in vertical columns, with rhythm marks beside them.

**Use when.** As precedent: a music history or ethnomusicology student is studying notation across cultures. Valuable for cross-cultural music courses comparing notation philosophies.

**Avoid when.** Modern performance needs (use jianpu or staff). Requires cultural context; present with sources.

**Visual grammar.** Vertical columns read right to left; pitch characters; rhythm dots and circles. Show transcription alongside the original.

**Interactions.** Hover characters to show the pitch and play it. Toggle between gongche and jianpu for the same melody.

**Build notes.** HTML vertical writing mode with annotations. Use HTML with CSS writing-mode for vertical text.

**Neighbors.** jianpu notation: modern Chinese numbered notation · neume notation: early Western notation · musical score: staff notation

**Corpus examples.** [Symbole gongche ⼻+ 凡](https://api.openverse.org/v1/images/4a92a4ec-f8c1-44af-8c55-11c2f786ea5a/thumb/); [Symbole gongche ⼻+ 四](https://api.openverse.org/v1/images/51e220b6-8126-4723-91a3-28d46035f948/thumb/); [Symbole gongche ⼻+ 上](https://api.openverse.org/v1/images/eab5e7ee-4ec5-4ab2-9b8b-b411fe53ff1c/thumb/) (3 corpus records)

---

### heraldry

**Tier:** precedent · **Data shape:** symbolic code / language · **Task:** identify / classify
**Also called:** heraldic chart

**Encodes.** Coats of arms: a shield's colours (tinctures), divisions and charges (figures) composed by strict rules and described in a technical language (blazon).

**Use when.** As precedent: a history or design student is studying identity systems, or how a formal grammar generates visual designs from text. Effective in history or design courses as an early visual identity system.

**Avoid when.** Modern brand identity is the topic. Rules differ across countries; state the tradition.

**Visual grammar.** Shield shape; tinctures by rule of tincture; divisions; charges; crest and supporters. Use correct tinctures and keep charges simple.

**Interactions.** Type a blazon and render the shield; click parts to see their blazon terms. Blazon-to-image generator.

**Build notes.** DrawShield renders blazons; SVG composition.

**Neighbors.** pictogram: icons · military symbology: composed symbols · family tree [node-link]: lineage that arms trace

**Corpus examples.** [Heraldry at Generalidad de Aragón](https://archive.org/download/heraldry-at-generalidad-de-aragon-endlos/__ia_thumb.jpg); [Door of the Allies Heraldry Plan](https://archive.org/download/door-of-the-allies-heraldry-plan/__ia_thumb.jpg); [Lampas with heraldry of Castile and León, from a royal Christian robe](https://archive.org/download/clevelandart-1939.48-lampas-with-heraldry/__ia_thumb.jpg) (69 corpus records)

---

### hieroglyphic sign list

**Tier:** precedent · **Data shape:** symbolic code / language · **Task:** identify / classify

**Encodes.** Egyptian hieroglyphs catalogued by category (Gardiner's sign list), each with its phonetic value, meaning and use as logogram or determinative.

**Use when.** As precedent or for history: a student is studying writing systems, ancient Egypt, or how signs combine sound and meaning. Useful for comparative writing systems lessons connecting pictures, sounds and meaning.

**Avoid when.** Modern communication design is the goal. Signs had multiple functions; avoid oversimplifying.

**Visual grammar.** Signs in category order with codes (A1, G17); transliteration; meaning. Group signs by Gardiner category with codes.

**Interactions.** Search by meaning; compose a name in hieroglyphs. Show how a word combines phonetic signs and determinatives.

**Build notes.** Unicode Egyptian Hieroglyphs block; JSesh for typesetting. Use Unicode hieroglyphs with a suitable font such as Noto Sans Egyptian Hieroglyphs.

**Neighbors.** cuneiform tablet: another ancient script · blissymbolics chart: modern semantic symbols · classification chart [grids-tables]: categorised list

**Corpus examples.** none with a public image (12 corpus records)

---

### knotted cord record

**Tier:** precedent · **Data shape:** symbolic code / language, quantities by category · **Task:** record / transcribe

**Encodes.** The Inca khipu (quipu): numbers and possibly narrative recorded in knots on hanging cords, using knot type and position for decimal place values and colour and attachment for categories.

**Use when.** As inspiration for tactile or physical data representation, or in history and mathematics for place value and non-written records. Effective for math lessons on base-10 place value through a non-written system.

**Avoid when.** A screen-based quantitative chart is needed. Many khipu remain undeciphered; present uncertainty honestly.

**Visual grammar.** A primary cord with pendant cords; knot clusters at place-value levels; colours by category. Show knot types and positions with a legend.

**Interactions.** Enter numbers and generate a khipu; decode a khipu into a table.

**Build notes.** SVG cords and knots; the Open Khipu Repository has data.

**Neighbors.** table [grids-tables]: the same numbers tabulated · stick chart [maps]: another physical chart · ledger [grids-tables]: record keeping

**Corpus examples.** none with a public image (4 corpus records)

---

### neume notation

**Tier:** precedent · **Data shape:** symbolic code / language · **Task:** read off a value
**Also called:** znamenny notation

**Encodes.** Early medieval Western notation for chant: marks above the text indicating melodic movement and grouping, later placed on staff lines; Znamenny notation is the Russian Orthodox counterpart.

**Use when.** As precedent: a music history student is studying how notation developed, or comparing notation that shows contour rather than exact pitch. Useful in courses connecting music, manuscripts and paleography.

**Avoid when.** Exact pitches are needed (use a musical score). Interpretation varies by scholarly tradition.

**Visual grammar.** Neumes above syllables of text; four-line staff in square notation; clefs. Show the manuscript image alongside the transcription.

**Interactions.** Play back a transcription with the neume highlighted. Highlight how neumes evolved into modern notes over time.

**Build notes.** Gregorio for typesetting chant; Verovio supports MEI neumes.

**Neighbors.** musical score: modern notation · gongche notation: another historical system · tone contour diagram: pitch movement in speech

**Corpus examples.** [Wikipedia Znamenny Musical Notation Table](https://api.openverse.org/v1/images/2004580f-d057-4178-ad1e-fbb9e9658350/thumb/) (4 corpus records)

---
