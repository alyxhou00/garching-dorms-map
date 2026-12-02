# Recipe: Google Maps rating and reviews via the built-in browser (tested, ~1 min per place)

WebSearch/WebFetch cannot reach Google Maps (consent redirect / JS shell / block page), so use the built-in browser
tools (mcp__Claude_Browser__*; load them with ToolSearch "select:mcp__Claude_Browser__tabs_create,mcp__Claude_Browser__navigate,mcp__Claude_Browser__get_page_text,mcp__Claude_Browser__find,mcp__Claude_Browser__computer,mcp__Claude_Browser__javascript_tool,mcp__Claude_Browser__tabs_close").
Other agents use the same browser pane: create your OWN tab with tabs_create and pass that tabId on EVERY call. Close it at the end.
Never sign in, never post, rate, or click "Write a review". If a consent page appears choose "Reject all".

1. navigate to https://www.google.com/maps/search/?api=1&query=<Name>+<Street>+<Town>&hl=en
   (a precise address usually opens the place directly; if a result list appears, open the matching one.
   If the house has no own listing, try the operator name + street; if still nothing, record "No Google listing".)
2. wait ~3 s, get_page_text: header has name, rating and "(count)". Empty text = still loading, wait again.
   Make sure the listing really is the residence (category, address) and not a neighbouring business.
3. find "Reviews", click the tab "Reviews for <name>".
4. Sort: find "Sort reviews" (or the "Sort" button), click, then click "Newest".
5. Scroll the review list (about x=220, y=450 in an 800x600 frame; scroll 10 ticks) until the loaded count equals the review count
   (about 10 per batch). For 100+ reviews, read at least the newest 40.
6. Extract with javascript_tool (read-only):
   Array.from(document.querySelectorAll('div.jftiEf')).map(r=>({name:r.getAttribute('aria-label'), stars:(r.querySelector('span[role="img"][aria-label*="star"]')||{}).ariaLabel, age:(r.querySelector('.rsqaWe')||{}).textContent, text:(r.querySelector('.wiI7pd')||{}).textContent, moreBtn:!!r.querySelector('button.w8nwRe'), ownerResp:(r.querySelector('.CDe7pd .wiI7pd')||{}).textContent}))
   If any moreBtn is true, click the "More" buttons and run it again. (Class names may change; fall back to get_page_text.)
7. "People also search for" sometimes lists other residences with ratings - note any residence name you see that might be missing from our list.
