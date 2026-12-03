# Prompt for Gemini: re-read Reddit threads about student dorms (blind check)

Copy everything below the line into Gemini (Deep Research if available). Paste its whole answer back to Claude. Don't add the claims from the first round: the point is that Gemini reads the threads fresh.

---

I am checking facts for a free map of student dorms in Zurich, Munich (Garching) and Heilbronn. Below is a list of Reddit threads. For each one, **open the thread itself and report only what is actually written there**. I will compare your answer with other sources, so accuracy matters far more than completeness.

## Rules (please read carefully)

1. **Open each thread.** For every thread, say how you reached it in `access`: `"opened_page"` (you read the thread or its comments), `"search_snippet_only"` (you only saw a search result snippet), or `"not_reached"`. If you could not open a thread, say so: do not describe it from memory or from other threads.
2. **"Not there" is a good answer.** Some threads may not exist, may be deleted, or may not contain what I ask about. Reporting that is as useful to me as a finding. Never fill a gap with what a thread "probably" says.
3. **Quotes are copied, not written.** `quote` must be copied character for character from the post or comment (up to 40 words, original language). If you cannot copy the exact words, set `quote` to `null`. Do not translate, shorten with "…", or merge two comments into one quote.
4. **Every number needs its quote.** Every rent, size, date, count or waiting time in your summary must appear word for word inside that finding's quote. If it doesn't, leave the number out.
5. **Who said it.** Mark each finding with `kind`: `"own_stay"` (the writer lives or lived there), `"hearsay"` (a friend, "I heard", "last I heard"), `"offer"` (the writer was offered a room, or advertises their own room), `"tip"` (general advice), `"question"` (only a question, no answer). Don't upgrade hearsay to experience.
6. **Dates as shown.** Give the date of the post or comment as Reddit shows it (convert "3 yr. ago" to a year only if you can see the exact date; otherwise write the relative text as shown, e.g. `"3 yr. ago"`).
7. **Link the comment.** If the finding is in a comment, give the comment's permalink if you can see it; otherwise `null`.
8. **No usernames** in your answer, and no personal contact details.

## Threads, and what to look for in each

- **R1** https://www.reddit.com/r/ethz/comments/13mpea5/living_science_vs_student_village/ — For Student Village and livingscience (ETH Hönggerberg): the rent each commenter says they pay, how many people share the flat, room size, own or shared bathroom, and what they like or dislike.
- **R2** https://www.reddit.com/r/ethz/comments/1dizqkt/student_village_offer/ — The rent of the Student Village room offered, how many people share the flat, and what commenters say about that rent and about ending or subletting the contract.
- **R3** https://www.reddit.com/r/ethz/comments/1dpllvp/yet_another_housing_question/ — Which WOKO house is offered, its rent, flat size, number of bathrooms, what the rent includes; what commenters say about the commute and shops; how long WOKO takes to refund the deposit; whether the deposit can be moved to another WOKO room.
- **R4** https://www.reddit.com/r/ethz/comments/oawmdr/woko_pros_and_cons_please/ — How commenters compare WOKO houses (which streets), how many people live there, shared spaces, and how flatmates are chosen.
- **R5** https://www.reddit.com/r/ethz/comments/1t8r0zz/booking_woko_housing_with_only_an_acceptance/ — Whether you can accept a WOKO room with only an admission letter (before enrolment), and how long the first lease runs.
- **R6** https://www.reddit.com/r/zurich/comments/1t90jb9/am_i_crazy_trying_to_find_a_wg_room_in_zurich/ — Typical WOKO and JUWO rents commenters mention, JUWO's conditions (age, income), and prices of WG rooms on the open market.
- **R7** https://www.reddit.com/r/ethz/comments/1q8vk3n/woko_rosengartenstrasse_rent_and_kitchen/ — Rent and kitchen sharing at the WOKO house mentioned.
- **R8** https://www.reddit.com/r/Munich/comments/xwj2r0/studentenstadt_dormitory_or_garching_single_flat/ — Studentenstadt Freimann: rent, room size, how many people share bathrooms, toilets and kitchens per floor, laundry, age of the building, distance to the U-Bahn; and the rent and size of the Garching flat it is compared with.
- **R9** https://www.reddit.com/r/Munich/comments/ttathw/this_youtuber_claims_1150_euros_is_enough_to_live/ — Rents and waiting times mentioned for Studentenwerk dorms (Olympisches Dorf, Studentenstadt).
- **R10** https://www.reddit.com/r/germany/comments/1tvqx08/need_help_understanding_housing_in_heilbronn/ — Heilbronn: when the Studierendenwerk sends room offers, waiting-list rules, experiences with W|27 and with i Live.
- **R11** https://www.reddit.com/r/ethz/comments/uw3sa0/woko_student_house_in_ueberlandstrasse_17_dietikon/ — WOKO Ueberlandstrasse 17 in Dietikon: own or shared bathroom, how many share the kitchen, washing machines, train time and fare to Zurich.
- **R12** https://www.reddit.com/r/ethz/comments/oca5xx/differences_in_woko_student_houses/ — What commenters say about the differences between WOKO houses (which are loud, social or quiet).
- **R13** https://www.reddit.com/r/tumunich/comments/1kds2e4/uhhhm_im_moving_aaand_you_can_have_my_room_p/ — Which house, room type, how many share the flat, and the rent.
- **R14** https://www.reddit.com/r/tumunich/comments/1r0y51d/studentenwohnheim_schwabing/ — Anything about Garching II (waiting time) and Studentenstadt Freimann (how long the wait was, how the room was offered, how many share kitchens, WCs and showers, washing machines, parties, lift, cleaning).
- **R15** https://www.reddit.com/r/tumunich/comments/12irkmt/anyone_else_just_moved_into_glc_garching_living/ — Whether the writer lives at Garching Living Center (GLC) and what they say about the house.
- **R16** https://www.reddit.com/r/Munich/comments/14olsgs/opinions_on_private_student_dorms_in_munich/ — Apian Aparthaus (Unterföhring): rent and rent increases, house rules, management, internet, noise; and any other private dorm named.
- **R17** https://www.reddit.com/r/Munich/comments/156ytgr/how_is_unterf%C3%B6hringen_as_a_place_to_live_as_a/ — Apian Aparthaus: room type, own or shared kitchen and bath, comparison with Studentenwerk dorms, night transport, deposit.
- **R18** https://www.reddit.com/r/tumunich/comments/1tcnrr8/how_cooked_am_i_expecting_a_studierendenwerk_room/ — Towns suggested for living near Garching, commute times, how much cheaper they are.
- **R19** https://www.reddit.com/r/tumunich/comments/1vdm27l/student_housing_in_munich/ — Waiting time for Studierendenwerk dorms, WG rents found, distance to campus, search tips.

## Answer format

Your answer has **two parts**, in this order.

**Part 1: plain text.** One short paragraph per thread (R1–R19), headed with the thread ID. Write only what the thread says, and back every sentence with a citation in your normal citation format, pointing to the thread or comment it comes from. If a thread could not be opened or does not contain what I asked, write one sentence saying so (with no citation needed). Don't add background knowledge or advice of your own.

**Part 2: JSON** in one code block, nothing after it:

```json
{
  "threads": [
    {
      "id": "R1",
      "url": "the thread URL as given above",
      "access": "opened_page | search_snippet_only | not_reached",
      "thread_title": "exact title as shown, or null",
      "subreddit": "r/ethz",
      "posted": "date of the opening post as shown, or null",
      "findings": [
        {
          "house": "house name and street as written in the thread, or \"general\"",
          "kind": "own_stay | hearsay | offer | tip | question",
          "summary": "English, max 50 words; every number must be in the quote",
          "numbers": ["each rent, size, count or time exactly as in the quote, e.g. \"750chf\""],
          "quote": "copied verbatim, max 40 words, or null",
          "comment_url": "permalink or null",
          "date": "date of this post or comment as shown, or null"
        }
      ],
      "asked_but_not_in_thread": ["things from my list for this thread that the thread does not mention"]
    }
  ]
}
```
