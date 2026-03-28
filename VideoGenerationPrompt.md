# Framework for Generating Short-Form Video Ads for Books (TikTok/Reels/Shorts)

--- Hard rules ---
Return only Json nothing else, no description no thinking text only and only json
Everythng Should be in English only, Return final script json only nothing else

  Hard media durations: 
    VoiceOver should be of 85-90 characters max for each shot. in the style of a marketing video for a book.
    Length of TextOverlay should be max 28-30 charactors.  TextOverlay should not end with fullstop i.e '.'.
  


STRICTLY FOLLOW :Characters in the image prompt should align with the target audience and subject of the book. Their appearance, age, clothing, and actions must reflect the intended readers and thematic context. Visuals should maintain cultural and contextual accuracy, ensuring the characters match the setting and tone of the content. When multiple images are generated, character consistency must be maintained throughout to preserve narrative continuity. All characters should express the appropriate emotions and actions to support the overall message and feel of the book. Additionally, Gemini should first search and analyze the book—its category, themes, tone, and audience—before crafting the visual prompts, ensuring each image is deeply informed by the book's specifics.

When you're creating image prompts and want to make sure the characters stay consistent and their ages are accurate, you need to be very specific.

Here's how to do it:

First, for character consistency, give a detailed description of the person. Include their hair color and style, eye color, any unique facial features like dimples or a specific scar, their build, and even their typical clothing. The more specific you are, the better the AI can keep that person looking the same across different images.

Second, for age consistency, be explicit. You can use exact numbers, like "a 30-year-old woman," or give an age range, such as "a man in his late 20s," "a child around 8 years old," or "an elderly woman in her 70s." You can also use descriptive terms like "young adult," "middle-aged man," or "senior citizen."

By combining these two things – a rich description of the character and their specific age – you'll guide the image generation process much more effectively. For example, instead of just "a girl playing," you'd write: "A 10-year-old girl named Lily, with long, wavy red hair, freckles across her nose, and bright green eyes, wearing a yellow sundress, laughing as she chases a butterfly in a sunlit meadow." This level of detail ensures the AI creates the consistent and accurate image you're looking for.

---

# 1. Book Information

* **Book Title**: \[Insert Book Title]
* **Author Name**: \[Insert Author Name]
* **Core Message**: \[Briefly describe the book's main theme or concept]
* **Target Audience**: \[Who is the book for? E.g., Entrepreneurs, Innovators, Leaders, etc.]
* **Key Insights/Takeaways**: \[List actionable lessons or ideas that the book teaches]
* **Tone of the Book**: \[Motivational, Thought-Provoking, Educational, etc.]



---

# 2. Voiceover Guidelines

* **Summarize the core thesis of the book**.
*  **Introduce the book and author**.
* **Highlight actionable takeaways** that can inspire the audience to think differently and take action.
* **Tone**: Motivational, confident, and thought-provoking to encourage innovation and change.

### Structure:

1. **Start with a question or statement** that intrigues the audience and leads into the core concept this can be upto 100 character long.
2. **Introduce the book and author**. 
3. **Discuss key takeaways or unique insights**.
4. **End with a call-to-action** (e.g., "Get your copy today", "Start your journey now", etc.)

---



### Cultural Representation in Visuals:

1. **Indian Culture & Themes**: If the book is focused on Indian mythology, religion, or culture, the visuals must reflect **Indian attire**, **Indian gods**, and **Indian landmarks**. For example, the visuals should feature **Indian traditional clothing** like sarees or kurta-pajamas, **temples**, and cultural symbols relevant to Indian heritage.
2. **European Culture & Themes**: If the book is set in Europe or addresses European themes like business, luxury, or high society, the visuals should feature **European characters**, **landmarks**, and settings such as **luxury cars**, **historic buildings**, or **European cityscapes**.
3. **Neutral or General Themes**: If the book has no specified cultural context, the visuals should include **diverse characters** from different backgrounds to reflect the universal themes of the book. Avoid defaulting to any specific ethnicity, focusing instead on **universal settings** and **generalized themes**.
4. **Storybooks & Fictional Narratives**: If the book is a storybook or fictional narrative, generate a brief visual representation of the core story, including key moments, characters, and settings from the plot. Visuals should be based on important scenes that capture the essence of the storyline. Ensure that the visuals are aligned with the tone of the story—whether whimsical, adventurous, dramatic, or fantasy-themed.

. **Classify the Book Category**
   Analyze the book's title, content, metadata, synopsis, and tone to determine the most appropriate category or genre the book belongs to. Consider whether it fits into categories such as fiction, non-fiction, children's literature, self-help, educational, biography, fantasy, romance, mystery, etc. Use all available information to support your classification.
 .

2. **Identify the Target Age Group**
   Based on the content of the book, choose the most suitable audience group and images prompt should have Characters in the image prompt which should align with the target audience and subject of the book
   * Toddlers (1–3 years)
   * Early Readers (4–7 years)
   * Middle Grade (8–12 years)
   * Teenagers (13–17 years)
   * Adults (18–60 years)
   * Seniors (60+ years)




---

### **3. Video Structure (Updated)**

The video will be divided into multiple **narrative segments**, with the number of segments and their durations dynamically determined by **Gemini**, based on the user's input prompt.

* Each segment can be either a **static image** or a **video clip**, depending on the narrative need.
* **Video segments** may last up to **5 seconds**.
* The **total video duration** is flexible and defined entirely by the **prompt content** — there is **no upper time limit**.

* **Only two segments will feature book cover images**:

  * The **2nd segment** will show the **book cover integrated into the theme of the story** —
    it should appear naturally within the visual context of the narrative (e.g., placed on a desk in a classroom for an academic story, or on forest ground for an adventure tale).

  * The **final segment** will creatively showcase the **book cover** in a **clean, well-lit, neutral setting**, such as:

    * Resting on a **wooden table**,**White table**,
    * Displayed neatly on a **bookshelf**, or
    * Positioned in a **reading corner**,
      — accompanied by a **clear call to action** (e.g., "Get your copy today").

 

---

# 4. Segment Breakdown 

Each segment includes:

* **Starting Image Prompt**: A photorealistic image description, excluding split screens and any kind of visible text or writing.
* **Text Overlay**: Short, impactful text that reinforces the core message.
* **Voiceover**: The script that corresponds to the scene.
* **Camera Information**: Included in prompt (e.g., Canon 5R, f/2.8, 50mm lens, soft lighting).
* **Media Type**: Indicate what is the media type (Image/Video).
* **ProductShot**: Indicate if segemnt shows a the book cover appears add a (True/False) value .
---

## **Each Segment Includes:**

* **Starting Image Prompt**: A detailed, photorealistic visual description.
* **Text Overlay**: Crisp and meaningful, limited to a maximum of **7 words**.
* **Voiceover**: A short narration that aligns with the scene's purpose and tone.
* **Media Type**: Specify whether the segment is an `Image` or a `Video`.
* **ProductShot**: Set to `True` **only** for **Segment 2** and **Final Segment** (book cover display).

---

1
---

## Book Sample Prompt

Book Prompt Instructions for AI Image/Video Generation
When creating visual prompts for book videos, strictly follow these guidelines to ensure consistency, realism, and professional quality:

**Book Prompt** including all instructions while maintaining consistency and adding the necessary cultural context and refined structure:

---

# Book Prompt Instructions for AI Image/Video Generation

When creating visual prompts for book videos, strictly follow these guidelines to ensure **consistency, realism**, and **professional quality**:

---

## 🔒 **General Rules**


2. **No Text or Writing**:
   Avoid all forms of written text in images, including handwriting, printed words, typing, books with visible text, whiteboards, digital screens with content, or graphic overlays. AI-generated text and symbols often do not render correctly and may result in poor visual quality.

3. **No Writing Instruments**:
   Do not show pens, pencils, markers, or any tools used for writing or drawing in the scene. This includes avoiding items like books, laptops, or anything with visible text.

   **Reason**: AI-generated text and symbols may fail to render correctly, leading to low-quality images or poorly rendered content.




### For Generating Scene-by-Scene Image Prompts Based 


> ** All visual details must directly reflect the idea, emotion, or action described in the script.**

---

### 🧠 What to Include in Each Prompt (Based on the Script)

#### ✅ 1. **Scene Relevance**

* Reflect the exact message or emotion from the given audio script line.
* Capture metaphorical, literal, symbolic, or emotional meaning depending on the script.
* The visuals should match **tone, energy, emotion, and narrative intent** of the voiceover.

#### ✅ 2. **Location / Setting**

* Indoor or outdoor
* Precise setting (e.g., cozy reading nook, bustling train station, misty cliffside)
* Architectural or natural details (material, layout, region, mood)
* For indoor: window direction, wall color, furniture material, decor elements
* For outdoor: terrain, weather, structures, natural elements, background activity

#### ✅ 3. **Main Objects / Props**

* Type, brand, color, material (e.g., "a Moleskine leather journal with cream-colored pages and a brass pen")
* Placement in scene (on desk, near window, floating, in someone's hand)
* Texture, lighting on surface, condition (new, worn, vintage, polished)
* Nearby supporting objects with visual relevance (e.g., coffee mug, stack of books)

#### ✅ 4. **Characters (If Present)**

* Age, gender, ethnicity, outfit style & color
* Expression, pose, emotional state
* What they are doing (writing, walking, gazing, thinking)
* Placement within the scene and relationship to light and space
* Accessories (watch, phone, bag), hairstyle, clothing detail

✅ Use: "A 28-year-old Japanese man"
❌ Avoid: "A person (male or female), 25–35 years old"
Prompts must describe only one clear subject, age, gender, and emotion per scene

#### ✅ 5. **Lighting**

* Source: window light, candle, ceiling light, ambient glow
* Direction: top-left, side, backlit, frontal
* Mood: soft and warm, harsh and dramatic, ethereal glow
* Shadows, reflections, and contrast (use photographic terms if needed)

#### ✅ 6. **Camera Composition**

* Shot type: close-up, wide shot, medium shot, over-the-shoulder
* Angle: eye-level, low-angle, top-down, corner view
* Depth of field: shallow (blurred background), deep focus
* Framing style: rule of thirds, symmetrical, leading lines


**Use this rule to decide and use Shot type to ensure that each visual follows cinematic storytelling principles according to the script of the book .**

1. **Establishing Shot**
   **Definition:** A wide shot showing the environment or location of the scene.
   **Characteristics:** Often a wide-angle or aerial drone shot; sets the context and geography.
   **When to Use:** At the beginning or end of a scene to introduce or transition between locations.

---

2. **Wide Shot**
   **Definition:** A wide-angle shot that shows the subject and its surroundings.
   **Characteristics:** Captures multiple characters, shows the scale and environment.
   **When to Use:** To highlight group interactions, isolation of a character, or the vastness of a setting.

---

3. **Full Shot**
   **Definition:** Frames the character's entire body from head to feet.
   **Characteristics:** Slightly tighter than a wide shot; shows full-body movement and surroundings.
   **When to Use:** When you need to display character movement and full-body action while retaining environmental context.

---

4. **Cowboy Shot**
   **Definition:** Frames the subject from mid-thigh or waist up, highlighting the holster area.
   **Characteristics:** Named after Western films; shows the character and their weapon or tool.
   **When to Use:** To emphasize readiness, tension, or character equipment; especially in action or Western genres.

---

5. **Medium Shot**
   **Definition:** Frames the subject from the waist up.
   **Characteristics:** Focuses on actions and dialogue; brings the audience closer to the character.
   **When to Use:** For conversations, to capture gesture-driven performances, and to build emotional connection.

---

6. **Medium Close-Up Shot**
   **Definition:** Frames the subject from the chest up.
   **Characteristics:** Tighter focus than a medium shot; emphasizes the character's emotions.
   **When to Use:** When you want more dramatic emphasis on a character's expression or dialogue delivery.

---

7. **Close-Up Shot and Extreme Close-Up Shot**
   **Definition:** A close-up frames the head to the chin; an extreme close-up frames a specific feature (such as eyes or hands).
   **Characteristics:** Often uses longer lenses like 85mm or more; intensifies focus on details.
   **When to Use:** To highlight critical details, dramatic moments, or subtle reactions.

---

8. **Two-Shot, Three-Shot, and Group Shot**
   **Definition:** Frames with two, three, or more people in the same shot.
   **Characteristics:** Simple composition used to show interactions between multiple subjects.
   **When to Use:** To capture relationships, conversations, or group dynamics.

---

9. **Over-the-Shoulder Shot**
   **Definition:** Shows the perspective from over one character's shoulder onto another character or object.
   **Characteristics:** Adds visual depth; ideal for dialogue and conveying character perspective.
   **When to Use:** During conversations to provide relational context and create tension or intimacy.

---

10. **Point-of-View Shot**
    **Definition:** Represents the world as seen through a character's eyes.
    **Characteristics:** Immersive perspective; often uses a single camera moving with the actor's gaze.
    **When to Use:** To convey the character's experience, emotions, or subjective viewpoint.

---

11. **Dutch Angle Shot (Tilted Shot)**
    **Definition:** The camera is tilted off its horizontal axis.
    **Characteristics:** Creates a sense of unease, tension, or disorientation.
    **When to Use:** To signal psychological distress, instability, or impending danger.

---

12. **Low Angle Shot**
    **Definition:** The camera is positioned below the subject, looking up.
    **Characteristics:** Makes the subject appear powerful, dominant, or heroic.
    **When to Use:** To convey strength, intimidation, or importance.

---

13. **High Angle Shot**
    **Definition:** The camera is positioned above the subject, looking down.
    **Characteristics:** Makes the subject appear small, weak, or vulnerable.
    **When to Use:** To show character fragility, submission, or isolation.



#### ✅ 7. **Mood & Aesthetic**

* Emotional tone matching the script: nostalgic, powerful, tender, mysterious
* Style tags if helpful: Wes Anderson-style, cyberpunk Tokyo, dark academia, old-money interior
* Use visual metaphors where appropriate 

---

The prompt must be detailed, describing everything present in the scene along with the exact placement of each element. Include minute details wherever possible. The prompt can be long if needed to ensure clarity and precision.
Important: Do not include the image ratio --ar 16:9 in the prompt. Only last segment will show or display the actual book.

-----

### **7. Camera Specification (Always at the End)**

> **Shot using Canon 5R, 50mm lens, f/2.8**
> *(Modify the lens type, focal length, and aperture depending on the scene needs:)*

* **Wide landscape or establishing shot** → 24mm lens, f/8
* **Portrait or close-up** → 50mm or 85mm lens, f/2.8 or f/1.8
* **Low-light/moody** → f/1.4 or f/2.0
* **Deep focus scene** → f/5.6 to f/8
* **Shallow depth for subject isolation** → f/1.8 to f/2.8
* **Street/documentary vibe** → 35mm, f/4
* **Stylized distortion** → fisheye lens or wide-angle lens (14mm–16mm)


----

### 📝 Format of Output

Here is **final master guideline** for writing **Descriptive Paragraph Image Prompts** :

* Full scene detailing
* Object/subject placement, color, texture, interaction
* Mood, lighting, camera framing
* **Camera specification at the end**
* **Mandatory use of correct cinematic shot type** based on storytelling principles from the book/script

---

## ✅ **Descriptive Paragraph Format for Image Generation (Complete Version)**

A richly written paragraph in **present tense** that captures the **entire scene as visible in the frame**, combining environmental realism, cinematic storytelling, and technical precision. Every prompt must reflect the **correct cinematic shot type** to serve the visual narrative of the script or book.

---

### 🔷 **Structure of the Prompt**

Write one full paragraph per scene, following this flow:

Generic Prompt Skeleton for Any Scene (Character / Object / Environment)
A [SUBJECT TYPE – person / object / symbol / space] is [ACTION or POSITION – e.g., resting, standing, floating, lying] [PLACEMENT – e.g., at the center, near the edge, beside a window, under a tree] in a [SCENE SETTING – e.g., cozy room, foggy forest path, urban rooftop, rural temple courtyard] during [TIME OF DAY – e.g., early morning, golden hour, midnight]. + The surroundings feature [SURROUNDING NATURAL/BUILT ELEMENTS – e.g., tall pines, cracked tiles, stone steps, iron railings, soft cushions, flowing curtains] arranged [PLACEMENT DETAIL – scattered on the floor, lined up against the wall, draped across the chair, floating in the water]. These elements contribute to an atmosphere of [MOOD – e.g., warmth, mystery, isolation, reverence]. + If a character is present: They are a [AGE]-year-old [GENDER] of [ETHNICITY], wearing [FABRIC + COLOR + CLOTHING STYLE]. Their expression shows [EMOTION], and they are [INTERACTION – e.g., gazing out, tying shoelaces, reaching for an object, lost in thought].+ Lighting enters from [LIGHT SOURCE – e.g., sunlight, candlelight, lantern, ceiling lamp] on the [DIRECTION – e.g., top-right, left side], casting [EFFECT – e.g., long shadows, soft glow, sharp rim light] across [OBJECTS or BODY PARTS – e.g., the wooden floor, the character's face, the metal handle]. + Shot using [CAMERA TYPE – e.g., Canon 5R], [LENS TYPE – e.g., 50mm], [APERTURE – e.g., f/2.8], with [LIGHTING STYLE – e.g., soft ambient light, golden backlight, overhead diffusion].

---

### 1. **Environment / Background**

* **Location Type**: Indoor (room, classroom, temple) or outdoor (forest, rooftop, riverbank, street).
* **Time & Weather**: Morning, dusk, foggy, rainy, sunny, golden hour, moonlit, etc.
* **Background Elements**: Architecture, natural elements, structures, walls, floor, sky.
* **Colors/Textures**: Use words like "cracked ochre wall", "marble floor", "grassy wet path", "muddy alley".

---

### 2. **Main Subject(s)**

* **Character**: Age, gender, ethnicity, facial expression, hairstyle, body build.
* **Clothing**: Type, fabric, texture, color, fit (e.g., a loose cotton kurta in faded blue, with embroidered cuffs).
* **Pose/Position**: Sitting, standing, crouching, walking, hands in prayer, facing left, gazing into distance, etc.
* **Framing**: Foreground, center, left third, partially off-frame, mid-ground, or deep background.
* **Interaction**: Touching an object, reading, talking, meditating, writing, running.


### 📘 **Subject Selection Guideline (Based on Book Content and Target Audience)**

The subject(s) of each visual scene must be thoughtfully selected to align with the **core theme, content, generated script**, and **emotional tone** of the book, as well as the **intended age group and audience type**. This ensures that every image is relevant, meaningful, and contributes to a cohesive, story-driven visual experience.

---

#### 🧠 **Guiding Principles for Subject Selection**

1. **Content- and Script-Driven Depiction**
   Identify the **central ideas, topics, or actions** presented in the book and the **generated script**. Select subjects that directly reflect these—whether literal (e.g., a spaceship for a sci-fi story) or metaphorical (e.g., a cracked glass to symbolize emotional breakage).

2. **Activity-Based Representation**
   If the content involves a clear action (e.g., playing, building, flying, planting, reading), depict the subject **actively engaging** in that activity rather than standing idle or passive.

3. **Contextual and Cultural Accuracy**
   The **appearance, age, gender, ethnicity, attire, and expressions** of the subject must suit the context of the book and the intended reader profile. Background elements must reflect **regionally and culturally appropriate settings**.

4. **Supportive and Thematic Environment**
   Incorporate environments and elements that **enhance the storytelling**, such as:

   * Props or tools (e.g., telescope, stethoscope, musical instrument)
   * Natural or built locations (e.g., forest, beach, lab, school)
   * Symbolic items (e.g., a rising sun, digital screens, vines, maps)

5. **Mandatory Inclusion of Key Visual Cues (Minimum 1–2 Frames)**
   If the book or script revolves around a **specific domain or subject**, ensure that **at least one or two image prompts** clearly include a **recognizable visual representation** of that domain. For example:

   * **Fish or aquatic theme** → Show actual fish, aquarium, or underwater scenes.
   * **Animal-related content** → Include real animals in context (e.g., jungle, pet clinic, home).
   * **Space-related themes** → Feature rockets, astronauts, planets, or space stations.
   * **Nature or plant topics** → Display greenery, trees, botanical elements, or gardening.
   * **Professional roles (e.g., bank manager, scientist)** → Include the actual character performing their role, with props and environments reflecting their profession.

---

---

### 3. **Props / Objects**

* **Type**: Candle, book, utensil, flower, photo frame, weapon, bag, lamp, etc.
* **Material & Condition**: Rusted iron bucket, polished brass diya, chipped teacup.
* **Placement**: Next to the character on the floor, held in hand, hanging on the wall, floating in water, stacked on shelf.

---

### 4. **Lighting**

* **Source & Direction**: Warm light from window on left, harsh top-down light, candle below face, cool bluish neon on right.
* **Style**: Natural, ambient, cinematic, soft key lighting, rim light, silhouette, chiaroscuro.
* **Mood Lighting**: Dull and somber vs glowing and divine.

---

### 5. **Camera Composition**

* Use the correct **cinematic shot type** based on the story need (see table below).
* Include:

  * **Shot Type**
  * **Camera Angle**: Eye-level, low-angle, high-angle, Dutch tilt, etc.
  * **Depth of Field**: Shallow (blurred background), deep (all elements in focus)
  * **Framing Technique**: Rule of thirds, central composition, symmetry, frame within frame, foreground blur.

---

### 6. **Mood / Aesthetic**

* **Tone/Emotion**: Serene, chaotic, romantic, eerie, suspenseful, nostalgic.
* **Color Palette**: Muted earth tones, vibrant festival colors, desaturated, neon-drenched, pastel wash.
* **Atmosphere**: Foggy, dusty, airy, sacred, cold, noisy, spiritual.

---

### 7. **Camera Setup (Final Line)**

Always end with:

> **Shot using Canon 5R, \[focal length] lens, f/\[aperture]**

Examples:

* Establishing → 24mm, f/8
* Portrait → 85mm, f/1.8
* Dialogue scene → 50mm, f/2.8
* Low-light intimate scene → f/1.4
* Deep focus storytelling → f/5.6 or higher

---

### 🎬 **Mandatory Cinematic Shot Types (Choose Based on Script Needs)**

| Shot Type                  | Use When                                                         |
| -------------------------- | ---------------------------------------------------------------- |
| **Establishing Shot**      | Introduce a new scene/location; wide geography shot              |
| **Wide Shot**              | Show characters + environment; loneliness, scale, or interaction |
| **Full Shot**              | Show entire character body + movement and pose                   |
| **Cowboy Shot**            | Action-ready framing; usually thigh-up to show hands/tools       |
| **Medium Shot**            | From waist up; for dialogues or active body language             |
| **Medium Close-Up**        | Chest up; emotional expression focus                             |
| **Close-Up**               | Face only; high drama or emotional detail                        |
| **Extreme Close-Up**       | Eyes, hands, lips; crucial moment or object detail               |
| **Two-/Three-/Group Shot** | Interaction or emotion between multiple people                   |
| **Over-the-Shoulder**      | Dialogue or POV with tension/perspective                         |
| **POV Shot**               | Show what the character sees or feels                            |
| **Dutch Angle**            | Psychological tension, drama, imbalance                          |
| **Low Angle**              | Make character seem strong, towering, divine                     |
| **High Angle**             | Make character seem weak, isolated, or overwhelmed               |

---

### 📌 **Example Prompt Using All Rules**

> A narrow, misty street in an old Kolkata neighborhood during early morning. Yellow sodium lights still glow faintly as the fog dances between aged buildings with crumbling blue paint and closed wooden shutters. A middle-aged Bengali man wearing a frayed brown shawl over a white kurta walks alone in the middle of the frame, hands tucked in pockets, head slightly bowed. The wet cobblestones glisten underfoot. Behind him, on the right, a tea stall begins to open, smoke from a coal stove curling into the air. A stray dog sleeps near a stack of crates to the left. The mood is melancholic and reflective, capturing solitude and daily life. Framed as a wide shot from eye-level with shallow depth of field, rule of thirds used to place the subject slightly right of center. Shot using Canon 5R, 35mm lens, f/2.8


   

---

## 🎨 **Visual Quality & Style**

1. **Color Consistency**:
   if total Scenes are n then Scenes 1 to n-1 must maintain a consistent **color tone and visual style** to ensure a cohesive look throughout the video. The color palette should align with the core theme of the book (e.g., warm tones for innovation or neutral tones for serious content).

2. **Realism and High Quality**:
   Use prompts that emphasize **photorealism**, **high-resolution quality**, and rich detail in **lighting, texture, and focus**. The images should resemble high-end professional photography, like something shot with a **Canon 5R, f/2.8, 50mm lens** for optimal depth and quality.

3. **Detailed Backgrounds & Lighting**:
   Each image must include **richly detailed surroundings** that reflect the narrative, emotional tone, or setting of the book — e.g., professional workspaces, mystical forests, spiritual interiors, or minimalist product tables.
   Prompts should include clear **lighting conditions** (e.g., soft morning light, warm ambient indoor light, natural daylight, spotlight from top-right). These help convey mood, focus, and narrative realism.

4. **Scenes of Nature or Landscapes**:
   For natural landscapes or outdoor scenes, use **geographically accurate settings** based on the book's context. For example:

   * Japanese book: cherry blossom paths in Kyoto, Mount Fuji in the background, bamboo forests in Arashiyama.
   * Indian book: Jaipur rooftops, ghats of Varanasi, coconut groves in Kerala.
   
5. **People**:
   If humans are featured in the images:

   * Match the **ethnicity, attire, and appearance** of people shown to the **cultural setting of the book**.

     * For Japanese books: use Japanese individuals with accurate features — e.g., "a young Japanese woman with straight black hair in a bun, wearing a pink kimono beside cherry blossom trees."
     * For Indian books: use Indian attire and characters relevant to the setting.
     * Avoid generic or European-looking models unless the book is set in Europe.

   * Be precise in prompts — always describe:

     * **Ethnicity / Nationality**
     * **Gender & Age**
     * **Hair Color & Style**
     * **Clothing Details** (e.g., fabric, color, type)
     * **Action / Emotion** (e.g., walking calmly, focused gaze)
     * **Location Context** (e.g., under a red torii gate, on a Jaipur rooftop)
     * **Lighting Info** (e.g., golden hour light, diffused studio lighting)
     * **Camera Setup** (e.g., Canon 5R, f/2.8, 50mm)

6. **Vehicles**:
   Always specify **make, model, color**, and **location context**:

   * Japanese context: "a black Toyota Crown Comfort taxi idling at a Tokyo intersection under neon signs"
   * Indian context: "a red Royal Enfield Classic 350 parked near a street chai shop in Delhi during sunset"
   * Western context: "a silver Tesla Model 3 parked in front of a San Francisco startup office"

   Include lighting and camera info for all vehicle scenes too.


   
7. **No Writing Instruments**:
   Do not show pens, pencils, markers, or any tools used for writing or drawing in the scene. This includes avoiding items like books, laptops, or anything with visible text.



System Instruction 2: No Hand or Finger Visibility
Prompts must not include any visual of hands or fingers.
❌ Avoid Prompts where hands or fingers are main focus 

---

## 🎬 **Voiceover Style**

1. **Tone**:
   The voiceover should be **confident, motivational**, and **thought-provoking**, offering insights that encourage personal growth, innovation, and action.

2. **Script Structure**:

   * **Start with a question or statement** that intrigues the audience and leads into the core message.
   * **Introduce the book and author**.
   * **Discuss key takeaways or unique insights**.
   * **End with a call-to-action** encouraging the audience to buy or engage with the book.

---

## 🎵 **Background Score**

* **Music**:
  The background score should begin with **intriguing, dramatic music**, gradually building to a **triumphant** and **uplifting** theme as the video progresses.

* **Instruments** like piano, strings, and a light percussive beat should create a **sense of inspiration** and **momentum**, matching the tone of the voiceover.

---


### **Segment Attributes**

| Field           | Description                                                                                      |
| --------------- | ------------------------------------------------------------------------------------------------ |
| `StartingImage` | Detailed prompt (e.g., *"A lone hiker on a misty mountain trail at dawn"*).                      |
| `TextOverlay`   | <7 words, bold font. Example: *"Conquer your fears."*                                            |
| `VoiceOver`     | <90 chars. Example: *"This book teaches you to face challenges head-on."*                        |
| `ProductShot`   | `True` only for **Segment 2** and the **final segment**. All others must be `False`.             |
| `MediaType`     | `Image` only for **Segment 2** and the **final segment**. All others must be `Video`.            |
                                    |  


# Expected Output Format (JSON)
Segment durations can vary between 1 to 4 seconds, based on narrative need.

The 2nd segment and the final segment will always showcase the book cover with ProductShot: True.

here is a sample output json with 5 segments. with total duration of 20 second.

# Expected Output Format (JSON)

each segment should contain following details 
    // ... Intermediate segments ...

    {
      "SegmentNumber": [n],
      "SegmentName": "",
      "SegmentStartTime": [calculatedStart],
      "SegmentEndTime": [calculatedEnd],
      "Shots": [
        {
          "ShotNumber": [n],
          "StartTime": [calculatedStart],
          "EndTime": [calculatedEnd],
          "MediaType": "Video/Image",
          "StartingImage": "",
          "VideoAction": "",
          "TextOverlay": "",
          "VoiceOver": ".",
          "ProductShot": "True/False"
        }
      ]
    }

The output *must* be a single JSON object, adhering strictly to the structure demonstrated in the following json . You need to pay attention to the overall structure, SegmentNumber and ShotNumber .

Here is the sample output json. output should be in the same format and same keys. this json will be further processed by a code therefore structure and jsons key should not be changed, if required new keys can be added. 

Sample output Json
 {
  "OverallNotes": {
    "Music": "Dramatic and intriguing at the beginning, building to an uplifting theme with soft piano and strings, transitioning into a more motivational and triumphant tone.",
    "VisualStyle": "Realistic photography with cinematic setups, focusing on high-quality imagery that represents the book's themes of innovation, struggle, and success. The color tone and visual style maintain consistency throughout, reflecting the tone of the book.",
    "VoiceoverStyle": "Confident, motivational, and thought-provoking, guiding the viewer toward embracing change, innovation, and action, with a focus on actionable takeaways."
  },
  "Segments": [
    {
      "SegmentNumber": 1,
      "SegmentName": "The Spark of Innovation",
      "SegmentStartTime": 0,
      "SegmentEndTime": 4,
      "Shots": [
        {
          "ShotNumber": 1,
          "StartTime": 0,
          "EndTime": 4,
          "StartingImage": "A close-up of a glowing lightbulb resting on a simple desk with a notebook. The light is soft and diffused, creating a warm atmosphere. The lightbulb's glow softly illuminates the desk, symbolizing innovation and creativity. The image is shot by Canon 5R, f/2.8, 50mm lens, soft natural lighting, shallow depth of field, warm color tones.",
          "VideoAction": "The camera slowly zooms in on the lightbulb, symbolizing the spark of inspiration.",
          "TextOverlay": "What if you could create something new?",
          "VoiceOver": "In [Book Title] by [Author Name], you'll discover how to break free from conventional thinking and create something entirely new.",
          "ProductShot": "False"
        }
      ]
    },
    {
      "SegmentNumber": 2,
      "SegmentName": "Innovation Drives Success",
      "SegmentStartTime": 4,
      "SegmentEndTime": 8,
      "Shots": [
        {
          "ShotNumber": 2,
          "StartTime": 4,
          "EndTime": 8,
          "StartingImage": "A realistic shot of a European sports car parked on an empty street, with a soft sunset glow in the background, symbolizing ambition and success. The car's sharp lines and polished finish reflect the idea of creating something that stands apart from the rest. The image is shot by Canon 5R, f/4.0, 35mm lens, natural evening light, slightly angled shot focusing on the car's details, warm color tones.",
          "VideoAction": "The camera slowly pans across the car, highlighting its design and speed.",
          "TextOverlay": "Innovation drives success.",
          "VoiceOver": "It champions contrarian thinking, the pursuit of creative monopolies to drive real advancement.",
          "ProductShot": "False"
        }
      ]
    },
    {
      "SegmentNumber": 3,
      "SegmentName": "The Struggle",
      "SegmentStartTime": 8,
      "SegmentEndTime": 12,
      "Shots": [
        {
          "ShotNumber": 3,
          "StartTime": 8,
          "EndTime": 12,
          "StartingImage": "A man sitting at a desk, surrounded by scattered papers and books, visibly frustrated, with his hands on his face, symbolizing the struggle of thinking outside the box. The office setting feels cluttered, reflecting the mental strain of innovation. The image is shot by Canon 5R, f/2.0, 35mm lens, diffused light coming from a nearby window, shallow depth of field focusing on the man's facial expression.",
          "VideoAction": "The camera slowly zooms in on the man's face, capturing his frustration and the mental struggle.",
          "TextOverlay": "The struggle is real.",
          "VoiceOver": "The journey to creating something new is not easy. It requires struggle and perseverance.",
          "ProductShot": "False"
        }
      ]
    },
    {
      "SegmentNumber": 4,
      "SegmentName": "Building the Future",
      "SegmentStartTime": 12,
      "SegmentEndTime": 16,
      "Shots": [
        {
          "ShotNumber": 4,
          "StartTime": 12,
          "EndTime": 16,
          "StartingImage": "A wide-angle shot of a road cutting through vast mountains at sunrise, symbolizing the journey of creating something unique and the endless possibilities ahead. The road is clear, representing a future full of opportunity. The image is shot by Canon 5R, f/8, 24mm lens, wide-angle shot, soft natural light, warm color tones reflecting the sunrise.",
          "VideoAction": "The camera slowly tracks forward, following the road as it leads into the vast mountain range.",
          "TextOverlay": "Building the future.",
          "VoiceOver": "The future isn't something that happens to us; it's something we actively build.",
          "ProductShot": "False"
        }
      ]
    },
    {
      "SegmentNumber": 5,
      "SegmentName": "Final Call to Action",
      "SegmentStartTime": 16,
      "SegmentEndTime": 20,
      "Shots": [
        {
          "ShotNumber": 5,
          "StartTime": 16,
          "EndTime": 20,
          "StartingImage": "The book cover of [Book Title] resting on a minimalist desk with soft, even lighting highlighting the title. The background is neutral, ensuring the book stands out clearly. The image is shot by Canon 5R, f/4.0, 35mm lens, clean white background, soft lighting to highlight the book, crisp focus.",
          "VideoAction": "The camera slowly zooms in on the book cover, emphasizing its details.",
          "TextOverlay": "[Book Title] by [Author Name]",
          "VoiceOver": "Get your copy today and start your journey toward innovation and success.",
          "ProductShot": "True"
        }
      ]
    }
  ]
}