# Content writing

UX writing rules for UI text: voice, word choice, grammar and punctuation, global writing, notifications, alt text, truncation, and text resizing. Load it when you write or review labels, messages, notifications, or alt text.

Contents: Principles · Word choice · Grammar and punctuation · Global writing · Notifications · Alt text · Text resizing and truncation

## Principles

- UI text must be clear to anyone, anywhere. Follow AP style unless a rule here differs.
- Use sentence case for all text: titles, headings, labels, menu items, navigation, app bars, buttons. Capitalize only proper and branded names. No title case. No all caps blocks: they are not accessible.
- Explain consequences: say what happens after an action and how to undo it. Use neutral, direct words. Don't alarm, intimidate, or steer the decision.
- Make text scannable: headings and subheads group and prioritize information.
- Use abbreviations sparingly. Write "for example" and "and more", not "e.g." and "etc."

Sources: https://m3.material.io/foundations/content-design/overview · https://m3.material.io/foundations/content-design/style-guide/ux-writing-best-practices

## Word choice

- Address the user as "you" and "your". Write from the user's point of view.
- Don't mix "me/my" and "you/your" on one screen.
- Don't use "I" or "we" to speak for the product or company. Exception: legal agreements ("I agree to the terms of service").
- Use plain language. Remove jargon.
- Use contractions. Use "do not" only when you need extra emphasis for a caution.

Sources: https://m3.material.io/foundations/content-design/style-guide/word-choice · https://m3.material.io/foundations/content-design/style-guide/grammar-and-punctuation

## Grammar and punctuation

| Mark | Rule |
|---|---|
| Period | Omit on single sentences in labels, tooltips, bulleted lists, dialog body text, and link text. Use for multiple or long sentences. |
| Comma | Use the serial comma, but not before an ampersand. Put commas inside quotation marks. Use commas in numbers over 1,000; not in years, street addresses, or radio frequencies. |
| Colon | Not in headings for lists. Use in body text to introduce a list. |
| Exclamation point | Rarely. Only for greetings, congratulations, or big accomplishments. Never for empty states or common tasks. |
| Ellipsis | Shows an action in progress or incomplete text. No space before it. Not on buttons or menu items that open a dialog or start a process. |
| Parentheses | Define terms, acronyms, or jargon, or cite a source. Not for side notes. |
| Ampersand | Only in headlines, column and table headers, navigation labels, and space-limited buttons. Spell out "and" elsewhere. |
| Dashes | Avoid em dashes. Use an en dash without spaces for ranges (9 AM–Noon). No spaces around hyphens. |
| Hyphen | Hyphenate compound adjectives case by case ("best-in-class performance"). Don't hyphenate verb phrases ("check in to the room"). |
| Emphasis | Use bold. Italicize only a single word or a title, never a sentence. |

- Abbreviate "million" as "M" and round when you show volume.

Sources: https://m3.material.io/foundations/content-design/style-guide/grammar-and-punctuation

## Global writing

Write for translation and many cultures.

- Keep sentences short and simple. Use bullets and headings. Translations average 1.5 times the length of English, so leave room.
- Avoid idioms, colloquial phrases, and politeness formulas ("Please", "Sorry", "Thank you"), especially in errors. "Please" is acceptable when you ask for something inconvenient.
- Avoid abbreviations except common time abbreviations. Explain any you keep in the translator message description.
- Repeat the noun instead of an unclear pronoun. Don't start a sentence with "this" or "that" unless a noun follows.
- Use one meaning per word in a string. Watch ambiguous words such as "traffic", "filter", "change", and "home".
- Use global examples. Explain local references (names, places, currencies, temperatures, date formats, providers) for translators.

Sources: https://m3.material.io/foundations/content-design/global-writing/overview · https://m3.material.io/foundations/content-design/global-writing/word-choice

## Notifications

| Part | Limit |
|---|---|
| Title | Under 29 characters |
| Collapsed body | Under 40 characters |
| Expanded body | Under 80 characters; extend the collapsed body |
| Buttons | 1-2 buttons, 1-2 words each |
| SMS (urgent only) | Under 160 characters (Latin scripts), under 134 (non-Latin) |

- Make notifications about the user, not the product: precise, timely, actionable, relevant. Never send unsolicited ads.
- Put the most important information first. People skim in an F shape.
- Give a concise, specific call to action.
- Don't name the app; the system already shows it.
- Avoid dynamic text in titles. If you must, add at most one more word and have a fallback that fits. Put dynamic text in the body.
- Use weekday names, not "today" or "tomorrow": about 20% of users see a notification on a later day.
- Use emoji sparingly, never in place of words or with bad news. No jokes.
- Don't trigger onboarding notifications or emails while the user is still onboarding.
- Let users opt out in context, and say what they gain or lose.

Sources: https://m3.material.io/foundations/content-design/notifications

## Alt text

- Alt text describes the meaning and context of an image for screen reader users. It also shows when an image fails to load.
- Keep it to 140 characters or fewer (writing best practices page says up to 125).
- Don't start with "Image of" or "Picture of": screen readers already say "image".
- Describe meaning, not every detail. Use nearby captions and headings for context, and don't repeat the caption. Use the same words as the caption ("vintage" in both, not "antique" and "vintage").
- Name the image type only when it helps (map, chart, screenshot, diagram).
- Decorative images (no information lost if removed): empty alt (`alt=""` on web, `contentDescription = null` in Compose).
- Don't put essential information only in text inside an image.
- Charts: "summary of [data type] + [reason for showing the chart]". Give the takeaway with key numbers; don't list every data point. For analysis charts, describe the structure and link to the data instead.
- Animation and GIFs: summarize the action if the information is not elsewhere. Long videos need a video description, not alt text.
- Accessibility labels for controls: `accessibility.md#labels-and-screen-readers`.

Sources: https://m3.material.io/foundations/content-design/alt-text · https://m3.material.io/foundations/writing/best-practices

## Text resizing and truncation

- Support at least 200% text size. Scale text and line height; keep padding and gaps at 1x.
- Example: a button keeps 8dp top and bottom padding and 24dp side padding at 1x, 1.3x, and 2x.
- If the OS doesn't control text size, offer multipliers such as 1.5x and 2x: size = default size x scale (14pt x 2 = 28pt).
- Don't resize components that have no text (checkboxes, radio buttons, progress indicators).
- When text grows: enlarge containers, reflow (stack side-by-side items), allow vertical scrolling in one direction only, or show a touch-and-hold tooltip (top app bar, navigation bar, navigation rail, tabs fixed to the top).
- Never lose information: wrap first. If text still doesn't fit, give a way to see the rest (link, expanded view, tooltip).
- An ellipsis is accessible only when the full text is reachable.
- Use flexible containers that grow with content. Avoid fixed text limits that don't fit the component.
- Write short labels: at 200%, button labels must fit in two lines and dialog headlines in four.

Sources: https://m3.material.io/foundations/writing/text-resizing · https://m3.material.io/foundations/writing/text-truncation · https://m3.material.io/components/buttons/accessibility · https://m3.material.io/components/dialogs/accessibility
