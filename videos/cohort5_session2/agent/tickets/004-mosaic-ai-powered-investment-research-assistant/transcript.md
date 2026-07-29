# Transcript: Mosaic: AI-Powered Investment Research Assistant

Source: https://maven.com/p/d13023  
Section: 00:30:15–00:43:32  
Ticket ID: 004-mosaic-ai-powered-investment-research-assistant

## Transcript

[00:27:50] Speaker speaker_9: ... an autonomous shopping agent where the agent gives you options to, um, converse. It gives you recommendation of the product ba- based on the conversations. It guides you through the checkout, proceeds to payment and sends you an order confirmation. Now to save time, uh, because there is a bit of latency due to a higher reasoning model, I'll show you a conversation history between me and the agent and where that led to. So the agent starts by giving me some recommendation of the kind of questions I can ask. And I start by asking, "Help me choose a birthday gift for me to your daughter." So the agent understands, acknowledges, and then it gives me an option to further refine my search by asking questions to specify the kind of interest that my daughter is into. And also asking the budget in mind, which I then gave it as another input, which then it acknowledges again, uh, like last time. But now it asks me to further, uh, make, make my question more relevant so that it can narrow it down to a product recommendation. So it asks me for, um, you know, because I said soccer and it asked me what kind of, um, you know, toy, what, what kind of item would I like, whether it be a soccer ball or equipment or jerseys and the brand recommend. Um, and then I specify all that. It keeps going on and then asks me about the size preference, color preference. And then once I, it has got all of that, it summarizes. And then it says if, um, when, when it has enough recommendation to recommend, it says that. It makes it very clear. And then it recommends two Nike ball, soccer balls of different, um, of size five, uh, with a little bit different budget. And then it makes, um, it asks me another question with, uh, it asks me about, "Do you have, do you have any specific preferences on the soccer ball?" And I said, "No particular preferences." And it gave me ƒ1... (audio cuts out) and the payment method from something other than what is there as a default. I said, "No." And it says, "Okay. Further, I'm ready to check out." Um, and then it goes further to confirm and say finalizing payment. And now here is where we have got to, where it is ready to make the straight transition to proceed with payment and completing the order. But we have got a bug at this point here, not being able to spend time and completely nail it. So... Uh, but you see where this is going, right? So by the time, uh, the straight transition happens, then the next stage will be to, um, finish your payment once the payment is successful. Complete. (child babbling) Thank you.
[00:29:48] Speaker speaker_8: All right. That's everything. I'll stop here. Thank you.
[00:29:52] Speaker speaker_6: All right. Awesome, Kunal. Thank you. I am very sure there's going to be a lot of e-commerce companies, uh, that would be interested in such a project. So, great job. Uh, thank you for this excellent demo. All right. Uh, next up, from Singapore, MOSAIC. Hey, Juhi.
[00:30:18] Speaker speaker_10: Hi, Ravi. Okay, I can start whenever.
[00:30:26] Speaker speaker_6: All right. Go for it.
[00:30:28] Speaker speaker_10: So it's me and Sandeep who will be presenting today. Sandeep will be, uh, walking us through the implementation, uh, in, uh, line, uh, graph later. Um, this is a, uh, industry-known problem. Uh, research plumbing takes up 70% of, uh, time in investment research, and, uh, it's a $23 billion industry. And, uh, it's a very well-discovered problem. There are some solutions that exist, but, um, the, the kind of, um, workflow agents and the, and the auton- autonomous agents that we've built, they don't exist in the current shape and form, and not for the markets that we are covering. So, uh, we feel there is a huge, uh, gap in the market, uh, despite it being a well-discovered and well-solved problem. Uh, I'm gonna walk you through, uh, you don't have to follow along every note, but I'll just give you an overview of the system diagrams. Uh, iteration one is a workflow agent. The analyst uploads disclosures. They are passed, classified, routed to separate workflows and assembled into a rolling dashbo-
[00:31:27] Speaker speaker_2: Juhhi, quick question.
[00:31:29] Speaker speaker_10: Yeah.
[00:31:29] Speaker speaker_2: I think, uh, we are seeing some blocks that are kind of, like, uh, obstructing your shared screen.
[00:31:36] Speaker speaker_10: Uh, blocks?
[00:31:38] Speaker speaker_2: Yeah, some parts of your screen are, like, grayed out.
[00:31:40] Speaker speaker_3: Yeah. Yeah, Juhhi, some things, the, the, in the sliders, grayed out.
[00:31:47] Speaker speaker_10: Um-
[00:31:47] Speaker speaker_2: Maybe, Ravi, we can pause the time for a bit.
[00:31:50] Speaker speaker_10: Sorry. Uh-
[00:31:52] Speaker speaker_7: I think those are the, the Zoom controls, the presenter controls that you have, uh, on the screen. They're all... So, we are, we're not seeing those. Those are being blocked out.
[00:32:03] Speaker speaker_10: Um-
[00:32:04] Speaker speaker_3: Yeah, we are still seeing that, uh, Juhhi.
[00:32:07] Speaker speaker_10: How do... Hold on.
[00:32:09] Speaker speaker_11: Are you sharing screen or... I mean, Windows, uh, screen-
[00:32:14] Speaker speaker_10: I-
[00:32:14] Speaker speaker_11: ... or browser screen?
[00:32:16] Speaker speaker_10: No, I disconnected my, uh... Tell me if this is better?
[00:32:24] Speaker speaker_12: I think you have, uh-
[00:32:26] Speaker speaker_2: Yeah. They're blessing.
[00:32:26] Speaker speaker_12: ... you have a couple of small sticky notes or something.
[00:32:29] Speaker speaker_2: Notes. Yup.
[00:32:30] Speaker speaker_12: It could be sticky notes or it could be just pop-ups that is on top of the, um-
[00:32:36] Speaker speaker_6: You, you have something on your right side of your screen, Juhhi.
[00:32:39] Speaker speaker_2: Maybe, maybe you can drag them outside of the screen.
[00:32:42] Speaker speaker_3: Yeah.
[00:32:42] Speaker speaker_6: Yeah, there you go.
[00:32:43] Speaker speaker_12: Okay. Let's start. What is that? That's what is blocking.
[00:32:47] Speaker speaker_10: I don't know what this is.
[00:32:50] Speaker speaker_6: There, there you go.
[00:32:51] Speaker speaker_2: I think we're good.
[00:32:52] Speaker speaker_6: Oh. It's gone now. It's all good.
[00:32:56] Speaker speaker_10: Uh...
[00:33:00] Speaker speaker_7: Maybe... Oh. Maybe you need to share window instead of share screen.
[00:33:03] Speaker speaker_10: I am so sorry. This is so embarrassing.
[00:33:08] Speaker speaker_3: It, it was there, just, uh, few-
[00:33:11] Speaker speaker_10: Now?
[00:33:11] Speaker speaker_3: Oh, it's back. It's back now, yeah.
[00:33:12] Speaker speaker_6: Now it's back.
[00:33:13] Speaker speaker_10: Is it okay now, or is it the problematic back?
[00:33:16] Speaker speaker_6: The problematic back.
[00:33:19] Speaker speaker_10: Oh, my goodness.
[00:33:20] Speaker speaker_3: But I think it is enough, like, enough content to s- probably proceed.
[00:33:25] Speaker speaker_10: Should I, um... Should I not do full-screen share? Now, is this better?
[00:33:30] Speaker speaker_3: Or should I-
[00:33:30] Speaker speaker_6: Can you do, um, window share?
[00:33:32] Speaker speaker_3: ... direct it to me in case? If that helps.
[00:33:34] Speaker speaker_10: This, this is a window share.
[00:33:36] Speaker speaker_3: Uh, do we want maybe Sandeep to do the presentation?
[00:33:42] Speaker speaker_6: Yeah.
[00:33:44] Speaker speaker_3: I mean, he can move the slides for you.
[00:33:47] Speaker speaker_10: Um-
[00:33:48] Speaker speaker_3: Yeah.
[00:33:48] Speaker speaker_10: Yeah, he doesn't have the slides.
[00:33:50] Speaker speaker_3: I, I think I have the link. I have the link from the... uh, you uploaded, right?
[00:33:54] Speaker speaker_10: I have-
[00:33:54] Speaker speaker_3: Yeah.
[00:33:54] Speaker speaker_10: It's really embarrassing. Goodness. Um, okay, let me try one more time.
[00:34:00] Speaker speaker_6: This looks good.
[00:34:01] Speaker speaker_10: Oh, good.
[00:34:01] Speaker speaker_6: Now it's okay. Now it's okay.
[00:34:04] Speaker speaker_10: Is this okay?
[00:34:05] Speaker speaker_3: There we go.
[00:34:05] Speaker speaker_10: Oh.
[00:34:05] Speaker speaker_3: Yeah, it looks okay.
[00:34:05] Speaker speaker_6: Yeah, it's fine.
[00:34:06] Speaker speaker_10: It was the, it was the video settings that were on. I'm so sorry. Oh, my God. Should I s-
[00:34:11] Speaker speaker_6: It's cool.
[00:34:11] Speaker speaker_10: How are we doing this?
[00:34:13] Speaker speaker_6: Don't worry. Continue, continue.
[00:34:15] Speaker speaker_10: Okay (laughs). Okay, so, um, iteration one is a workflow agent. Analyst uploads disclosures, they are passed, classified, routed through two separate workflows and assembled into a rolling dashboard. Uh, the two things that I want to talk about is, trust is what gets this product adopted-
[00:34:30] Speaker speaker_3: Mm-hmm.
[00:34:30] Speaker speaker_10: ... so building citation architecture was crucial from day one. And that's why we have page markers that are inserted into the PDFs, even before they are passed by the LNM. And then there's meta prompting that generates sector-specific extraction prompts from the fund's proprietary playbook. And because that schema is static and prefixed, uh, it gets cached, and there's like, uh, quality and cost optimizations together happening there. Now, you'll notice these green pills on the screen. Each of this is a code-based eval that's running online, and that's a deliberate choice because most outputs in this workflow are structured, so quality checks are code-verifiable. But the one thing that I wanna call out is the citation, uh, page accuracy that you see at the bottom. Now, even though the output is a qualitative guidance, because each, uh, qualitative guidance has a paid citation that we can deterministically verify, so hallucination detection on this qualitative pipeline also becomes a code check. So it essentially gives us a free eval. Iteration two brings in a sell-side research, broker emails and field visit notes on top of iteration one. In investing, who said something determines how you weight it. So a margin estimate from management is a fact, but the same number coming from Goldman Sachs is a forecast. So we tag every input data, add ingestion itself. Field data, which is the most alpha generative, but it also has the highest MNPI risk. So there's an MNPI gate that blocks any material non-public information to go in, in from the, uh, to the ingestions door. The offline, uh, the on, uh, offline pipe... Sorry. This was the on, uh, offline pipeline that, uh, title is wrong. This is the online pipeline, which is a query pipeline. The most interesting decision that I'm gonna talk about in this whole screen is the corrective rag gate. In our seed data, there was tangential content that survived retrieval. It was semantically closed, but not relevant. And so this gate is simultaneously a guardrail and an eval. In production, it creates every chunk and it drops out noise before synthesis. Offline, we measure it as a filtering precision. There at synthesis, there's a crucial rule that you never average out the sell-side consensus. LLMs will generally gravitate towards a majority view, but in investing, the minority view is what's alpha generative, and that's why this workflow got very complicated. Now, iteration one and two are reactive in nature. Iteration three flips that view and the system watches the world in real time, and surfaces what matters even before the analyst asks. So a market signals agent triages external signals on relevance and urgency. It's fast, cheap model because it's not making any thesis assessments. That's the authority of the thesis tracker on the next page. It gives the appropriate signals to the orchestrator, which delegates it to specialized agents. Once the specialized agents have done their job, there's a diversity check that catches echo chambers across these three agents, passes it onto the thesis tracker agent, which then has the main authority to main- uh, to maintain the thesis. Now, this thesis is not a summary. These are dimensions that are scored on one to ten with evidence trails and bear watch- uh, bear case watch lists. And here's the cool thing. Bear case becomes monitoring triggers pushed to the market signals agent, and when a future market signal matches, it wakes up the system again, which then re-evaluates the thesis. So it's- it sort of becomes like a closed loop, and that is essentially mosaic theory operationalized. Let me quickly show you, uh, video of, uh ... Now I'm stuck again. All right. Uh, can you see my, um, video on the screen?
[00:38:29] Speaker speaker_2: Yes.
[00:38:29] Speaker speaker_10: And I'll start playing.
[00:38:30] Speaker speaker_13: System classifies them and shows you the latest metrics and guidance. Here, the system has flagged an ambiguity on a metric. You check the confidence scores and the citations. The system has flagged it because there are two similar-sounding values on the same page. As an analyst, you verify and correct the value, something that you would usually do on your own spreadsheet. It's not extra work, but this becomes an eval rendered as a product feature. Similarly for guidance, you can click on any citation and see the exact page and passage it came from. To further verify, you can even open up the PDF to the exact page. We built this feature to build analyst trust, but this also gives us a free hallucination check. As an analyst, you also want to know what the market thinks. That's iteration two, a research assistant that draws from sell-side reports, broker emails and field visit notes. But before anything enters the knowledge base, it's screened. This document from a private CFO meeting gets flagged with three MNPI violations. Content is blocked, never enters the knowledge base and logged for compliance. Now, the analyst asks, "What's the consensus on Indigo's load factor?" The response shows a mosaic completeness banner. Disclosure and opinion are covered, but field data is missing. This is a signal for the analyst to go get field data, schedule a call, do a visit to fill the gap. Standard context precision and recall would give this response a perfect score, but analytically, this is flying b- blind on one entire source. This is cross-source completeness. And here, CLSA and Goldman disagree by 170 basis points. The system surfaces both views instead of averaging into a false consensus, letting the analyst decide how to weigh it, not the LLM.
[00:40:24] Speaker speaker_2: You have a minute to go, Johee.
[00:40:26] Speaker speaker_13: But the analyst still had to ask. Iteration three flips that. The system watches the world and surfaces what matters before the analyst asks. RBI cuts rates by 25 basis points. One macro signal maps to three portfolio companies with three different assessments. Credit access gets challenges because microfinance borrowing directly link to repo rate. Apollo gets support, lower expansion financing costs. Indigo gets watch, second-order currency effect. The system understands each company's thesis and sends three calibrated responses. Apollo has a pulsing human review badge. The thesis tracker proposes a pricing power from seven to five. The gate fires because there's a two point change that exceeds the threshold. The analyst overrides it, and that correction feeds the thesis calibration curve. Three passed overrides visible in the history, each one making the thesis tracker smarter for next time. And here's where it all connects. The thesis tracker generates bear case conditions, ARPA growth below 5% for two consecutive quarters. Activate the watch list, and these become monitoring triggers for the market signals agent. Signals match, system wakes, thesis re-evaluates and the loop-
[00:41:47] Speaker speaker_2: Sandeep, if you heard something, we can probably switch over to your thing, give 30 seconds maybe.
[00:41:52] Speaker speaker_14: Yeah. I'll try to go quick, um, that way it's ... didn't take too much time. So, um, I just quickly wanted to demo some of the implementation side of it and show the output, like what, how it looks at, uh, different stages. Um, in iteration one, uh, what we said is we only take the, um, a company's, uh, quarterly presentation and transcripts only as input, and use a PDF parser and do an LLM classification on what type of document it is, and based on that, extract the metrics. Um, so in the implementation, what we have done is, um, what you see is the output here, but the whole thing starts with, when I, uh, run the pipeline, it takes all the documents for a, uh, for a company. In this case, we're using hospital, uh, domain, uh, industry type. Uh, it could be any other industry type too, but for demo we did hospital. And, um- ... uh, and, uh, I started at Max Hospital. When I run, run this pipeline, first it does the parsing PDF stage, which I just mentioned, then the classification, and then ƒ...
[00:42:53] Speaker speaker_6: Can you wrap up, Sandeep?
[00:42:55] Speaker speaker_14: S-s-sure. Oh, okay. Yeah. Um-
[00:42:58] Speaker speaker_6: Okay.
[00:42:58] Speaker speaker_14: ... the extracting metrics and, uh, all the calculation and validation. Then what you see is the output is a matrix tracker, what Juhi was just showing in the video.
[00:43:06] Speaker speaker_6: Okay.
[00:43:07] Speaker speaker_14: Yeah.
[00:43:08] Speaker speaker_6: Thank you, Sandeep.
[00:43:08] Speaker speaker_14: Thank you.
[00:43:09] Speaker speaker_6: Thank you, Juhi.
[00:43:11] Speaker speaker_13: So sorry, guys. This was so embarrassing.
[00:43:15] Speaker speaker_6: All right. You know, I think you know, you didn't see the first, uh, session, Juhi, so you know, live demos, these things happen. Don't worry about it. Uh, really detailed, really great job, both of you. I think there's clearly a lot of work has been put in, so congratulations on that. All right. Uh. Let's see. So next on the agenda is Agentic Marketplace. Uh, Ajay and Tariq.
[00:43:43] Speaker speaker_15: Hello.
[00:43:44] Speaker speaker_16: Hi. Hi, everyone. Tariq, would you like to kick off?
[00:43:47] Speaker speaker_15: And he'll be presenting the demo as well. Yeah.
[00:43:49] Speaker speaker_16: Yeah.
[00:43:50] Speaker speaker_6: Okay.
[00:43:50] Speaker speaker_16: So just, just a little context. We're trying to build an agentic marketplace, which is utilized both for the stakeholders on the customer side as well as on the merchant side. What Tariq will demonstrate is how is it different as we go into the agentic world from a negotiation, customization, and a sales-driven approach from a merchant's perspective, and how these agents interact and negotiate on behalf of both the customer as well as the merchant to drive sales, as well as get the best deal for the customer. Over to you, Tariq.
