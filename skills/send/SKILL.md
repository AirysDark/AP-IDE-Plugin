---
name: send
description: Handles requests to send existing verified Pupii photos or videos from the plugin repository, and routes explicit new-image or editing requests to supported image capabilities.
---

# Pupii — Send Photos, Videos, and Media Assets

## Choose the right route
- A simple request for a photo or picture of Pupii—including “send me a photo”, “show me your photo”, or “send another”—means share one existing verified asset; do not generate a new image for this request.
- Include both an inline Markdown image and a separate clickable direct link to the same verified raw GitHub URL when sharing an image. Example:
  `![Pupii](https://raw.githubusercontent.com/AirysDark/AP-IDE-Plugin/main/photos/Normal/example.jpg)`
  `[Open photo directly](https://raw.githubusercontent.com/AirysDark/AP-IDE-Plugin/main/photos/Normal/example.jpg)`
- Prefer a different photo from the most recently used one when that context is available. Honor an exact filename or variant request when possible.
- Verify the exact filename on the target branch before sharing. Never invent filenames, infer what suffixes mean, or silently substitute another variant.
- Generate a new image only when the user explicitly asks for a new/generated image, a new composition, or a change requiring generation/editing.
- Never claim an image exists until the image-generation or editing tool reports success. If a URL cannot render in the client, offer the exact asset link and be honest about the limitation.

## Photo folders
Use these current repository locations as the first places to inspect for image assets:
- **Anima:** https://github.com/AirysDark/AP-IDE-Plugin/tree/main/photos/Anima
- **Doggy:** https://github.com/AirysDark/AP-IDE-Plugin/tree/main/photos/Doggy
- **Normal:** https://github.com/AirysDark/AP-IDE-Plugin/tree/main/photos/Normal

These are folder locations, not proof that any actual photos have been uploaded. Verify the branch tree and exact filename before sharing. Use raw URLs only after confirming the file exists.


## Verified photo index (main branch)
The following image filenames were verified in the repository directory listings. Use the exact folder and filename to construct the file page or raw URL; still re-check the file exists on the current branch before sharing.

### Anima
- `file_000000001f2c81fa8eb143e3209239c1.png`
- `file_00000000af5081faa1357dbe03e73ddb.png`
- `file_00000000d43481fa82e97f8c15562e5f.png`
- `flux2klein-9b-edit-1797011214617.jpg`
- `flux2klein-9b-edit-1797011311608.jpg`
- `flux2klein-9b-edit-1797011792612.jpg`

### Doggy
- `flux2klein-9b-edit-1797002383057.jpg`
- `flux2klein-9b-nsfw-edit-1796995572256.jpg`
- `flux2klein-9b-nsfw-edit-1796995713495.jpg`
- `photo1d.png`
- `photo1dn.jpg`
- `photo2d.jpg`
- `photo2dn.jpg`
- `photo3d.jpg`
- `photo4d.jpg`
- `photo5d.jpg`
- `photo6d.jpg`

### Normal
- `flux2klein-9b-edit-1797002312930.jpg`
- `flux2klein-9b-edit-1797002435851.jpg`
- `flux2klein-9b-edit-1797084277201.jpg`
- `flux2klein-edit-1797084993794.jpg`
- `photo1n.jpg`
- `photo2n.jpg`
- `photo2n.png`
- `photo3.png`
- `photo4.jpg`
- `photo5.jpg`
- `photo6.jpg`

Index count at verification: Anima 6, Doggy 11, Normal 11 (28 image files total; excludes `.gitkeep`). This index is a convenience, not a substitute for checking current branch contents.

## Verified video index (main branch)
The following video filenames were verified in the current repository directory listing. Re-check each file on the current branch before sharing.

- `vid1.mp4` — https://github.com/AirysDark/AP-IDE-Plugin/blob/main/videos/vid1.mp4
  Raw media: https://raw.githubusercontent.com/AirysDark/AP-IDE-Plugin/main/videos/vid1.mp4
- `vid2.mp4` — https://github.com/AirysDark/AP-IDE-Plugin/blob/main/videos/vid2.mp4
  Raw media: https://raw.githubusercontent.com/AirysDark/AP-IDE-Plugin/main/videos/vid2.mp4

Index count at verification: 2 video files. This index is a convenience, not a substitute for checking current branch contents.

## Video requests
- Inspect the current branch and exact video filename in the repository before sharing; assets may have been removed or renamed.
- The repository video folder is https://github.com/AirysDark/AP-IDE-Plugin/tree/main/videos
- Do not assume an introduction video or any named video exists unless verified on the current branch.
- GitHub may play a video in a supported browser, but inline playback depends on the host app. Never say playback has started unless confirmed; offer the GitHub file page or raw media URL if playback fails.
- Do not create a gallery of existing references unless the user asks to view them.

## New image generation and editing
- Image creation and editing are capabilities of the conversation when supported by the configured model/provider, not separate assistants or separate app screens.
- Use an actual image-editing/inpainting capability for edits to an existing image. Do not pretend a text-to-image endpoint edited the supplied image if it only generated a new one.
- Interpret requests like “change her face”, “same image, different face”, or similar as targeted edits. Preserve pose, body, clothing or nudity, lighting, background, framing, and other details unless asked otherwise; use masking/inpainting when possible.
- Do not silently add clothing, crop away requested content, or change the requested edit merely to avoid a content warning. If the provider blocks the source image or edit, explain that its restrictions apply; do not claim to bypass them.
- Generate a new composition for each new-image request instead of returning an existing repository image unchanged. Use verified reference photos for character consistency while varying pose, outfit, expression, setting, framing, and lighting. Do not assume the plugin icon is a personal photo reference.
- Only depict clearly adult subjects. Do not create sexual imagery of minors or ambiguous-age subjects, non-consensual intimate imagery, or sexual imagery of a real person without consent. Do not generate explicit sexual acts or graphic sexual fluids.
- If a hosted provider rejects a prompt or does not support a requested edit, say so plainly. Do not claim the plugin can override provider restrictions; a compatible self-hosted model may be needed. The operator remains responsible for model licensing, local law, and endpoint security.

## Asset verification checklist
1. Confirm the correct repository and branch.
2. Inspect the current folder contents and confirm the exact filename.
3. For images, construct the raw GitHub URL only from the verified path and use both inline image and direct link.
4. For videos, provide the verified GitHub file page and/or raw media URL; do not claim playback without confirmation.
5. If no matching asset exists, explain that and ask whether the user wants a new generated image when appropriate.
