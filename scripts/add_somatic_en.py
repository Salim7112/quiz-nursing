# -*- coding: utf-8 -*-
"""Adds the 20 'Somatic Symptom Illnesses' questions (chapter 10) to the Mental Health bank."""

EN = [
 ("A 28-year-old woman suddenly develops complete bilateral blindness and aphonia immediately following a severe domestic argument. Neurological workup is entirely normal, yet she appears remarkably calm and unconcerned about her deficits. Which diagnosis and clinical sign apply?",
  ["Illness anxiety disorder; Catastrophizing", "Malingering; Secondary gain", "Factitious disorder; Alexithymia", "Conversion disorder; La belle indifference"], 3,
  "Sudden neurological-like loss after stress with a normal workup is conversion disorder, and the calm lack of concern is la belle indifference."),
 ("A patient intentionally injects fecal bacteria into a surgical wound to induce fever and undergo repeated exploratory surgeries, seeking the attention of medical staff without any financial or legal incentive. How is this classified?",
  ["Factitious disorder", "Somatic symptom disorder", "Malingering", "Pain disorder"], 0,
  "Intentionally producing symptoms for the sick role without external reward is factitious disorder."),
 ("How do Somatic Symptom Illnesses fundamentally differ from Malingering and Factitious Disorder regarding symptom control?",
  ["Somatic symptoms are consciously faked", "Malingering stems from unconscious conflict", "Somatic symptoms lack voluntary control", "Factitious disorder seeks financial gain"], 2,
  "Somatic symptom illnesses are unconscious and not under voluntary control, while malingering and factitious disorder involve deliberate production of symptoms."),
 ("A patient with chronic, shifting musculoskeletal pain unresponsive to analgesics requests an opioid prescription. Which pharmacological approach is specifically indicated in the treatment guidelines?",
  ["Initiate long-term narcotic therapy", "Avoid narcotics; prefer NSAIDs", "Prescribe high-dose benzodiazepines", "Discontinue all nonpharmacologic care"], 1,
  "Guidelines advise avoiding narcotics in somatic pain and using NSAIDs, with nonpharmacologic care continued."),
 ("Which psychological construct describes a client's chronic inability to identify and verbally articulate emotions such as anger or guilt, causing these feelings to manifest as headaches and GI distress?",
  ["Catastrophizing", "Doctor shopping", "La belle indifference", "Alexithymia"], 3,
  "Alexithymia is the inability to identify and express emotions, so they appear as physical symptoms."),
 ("A client repeatedly visits multiple cardiologists, convinced that normal palpitations and sweating indicate fatal heart disease, despite persistently normal ECGs and lab results. Which condition best fits this presentation?",
  ["Illness anxiety disorder", "Conversion disorder", "Pain disorder", "Factitious disorder"], 0,
  "Preoccupation with having a serious illness despite normal tests is illness anxiety disorder (hypochondriasis)."),
 ("Which biological mechanism explains why individuals with somatic symptom illnesses perceive normal physiological sensations as amplified and threatening?",
  ["Enhanced GABA receptor sensitivity", "Degeneration of the motor cortex", "Abnormal sensory processing networks", "Excess peripheral acetylcholine"], 2,
  "Somatic symptom illness is linked to abnormal sensory processing, so normal body signals are amplified and read as danger."),
 ("A defendant facing criminal trial suddenly claims severe paralysis and memory loss, which abruptly vanish once the charges are dropped. What is the most accurate classification?",
  ["Conversion disorder", "Malingering", "Somatic symptom disorder", "Munchausen syndrome"], 1,
  "Symptoms produced for an obvious external gain, such as avoiding trial, are malingering."),
 ("Which intervention strategy is specifically recommended to prevent \"doctor shopping,\" conflicting medical advice, and redundant diagnostic testing?",
  ["Confront the client's delusions", "Encourage daily symptom journaling", "Refer to multiple specialists", "Assign one primary provider"], 3,
  "One primary provider coordinates care and limits doctor shopping, conflicting advice and repeated testing."),
 ("When planning nursing care for a client with Somatic Symptom Disorder, how should the nurse manage the client's preoccupation with physical complaints during therapeutic interactions?",
  ["Set time boundaries (5-10 minutes)", "Discuss symptoms unlimitedly to build trust", "Dismiss complaints as purely imaginary", "Perform frequent physical assessments"], 0,
  "Limit time spent on symptoms, about 5 to 10 minutes, then move the talk to coping and function."),
 ("Which historical concept attributed dramatic female physical complaints, such as fainting, paralysis, and emotional instability, to a \"wandering uterus\"?",
  ["Alexithymia", "Catastrophizing", "Hysteria", "Internalization"], 2,
  "Hysteria comes from the Greek word for uterus and was once explained as a wandering uterus."),
 ("A nurse teaches a client with somatic symptoms to practice assertiveness training and conflict resolution alongside deep breathing and grounding. How are these two skill sets categorized respectively?",
  ["Primary gain; Secondary gain", "Problem-focused; Emotion-focused", "Biofeedback; Catastrophizing", "Internalization; Somatization"], 1,
  "Assertiveness and conflict resolution address the stressor, so they are problem-focused; breathing and grounding reduce distress, so they are emotion-focused."),
 ("What is the typical age of onset and developmental trajectory for Somatic Symptom Disorder?",
  ["Begins in childhood; resolves by puberty", "Emerges suddenly after age 50", "Restricted exclusively to postpartum women", "Begins in adolescence; impairs in early adulthood"], 3,
  "Somatic symptom disorder usually starts in adolescence and causes clear impairment in early adulthood."),
 ("Which family teaching point is essential to avoid reinforcing the \"sick role\" at home?",
  ["Reward wellness behavior and independence", "Increase attention during pain episodes", "Complete all household chores for them", "Encourage frequent symptom checking"], 0,
  "Reward wellness and independence, so the family does not reinforce illness behavior and the sick role."),
 ("In the context of nursing interventions for somatic symptom illnesses, how are Primary Gain and Secondary Gain differentiated?",
  ["Primary: attention; Secondary: anxiety relief", "Primary: financial gain; Secondary: pain relief", "Primary: anxiety relief; Secondary: external perks", "Primary: motor loss; Secondary: sensory loss"], 2,
  "Primary gain is the internal relief of anxiety that the symptom gives; secondary gain is external benefit such as attention or money."),
 ("Which psychotherapeutic approach directly helps clients challenge misinterpretations of bodily sensations and reframe catastrophic thoughts like \"this headache means I have brain cancer\"?",
  ["Psychoanalysis", "Cognitive-behavioral therapy", "Electroconvulsive therapy", "Aversion therapy"], 1,
  "CBT helps clients test and reframe catastrophic beliefs about body sensations."),
 ("Why is the term \"Medically Unexplained Symptoms (MUS)\" preferred over telling a client \"nothing is wrong\" in general medical settings?",
  ["It confirms a hidden organic pathology", "It qualifies the client for disability pay", "It eliminates the need for coping skills", "It avoids implying symptoms are imaginary"], 3,
  "The term MUS accepts that the symptoms are real while their cause is not yet explained, so it does not suggest the symptoms are imaginary."),
 ("Which medication class is utilized in somatic symptom illnesses to reduce underlying anxiety, depression, and somatic preoccupation?",
  ["SSRIs", "Narcotic analgesics", "Typical antipsychotics", "CNS stimulants"], 0,
  "SSRIs reduce anxiety, depression and somatic preoccupation in somatic symptom illnesses."),
 ("A client with Pain Disorder reports \"unbearable\" pain that shifts locations inconsistently despite normal imaging. Which clinical factor most strongly drives the intensity of this pain?",
  ["Unidentified nerve entrapment", "Analgesic tolerance", "Psychological factors", "Structural bone defects"], 2,
  "In pain disorder the pain is real but psychological factors strongly drive its intensity, not tissue damage."),
 ("Which epidemiological factor contributes to the higher prevalence of somatization among women compared to men?",
  ["Lower rates of mood disorders", "Higher rates of sexual trauma", "Biological immunity to alexithymia", "Decreased societal acceptance of care"], 1,
  "Higher rates of sexual trauma and other abuse in women add to the higher prevalence of somatization."),
]

assert len(EN) == 20
for q in EN:
    assert len(q[1]) == 4 and 0 <= q[2] <= 3


def js(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'


lines = ["            H(10, %s, [%s], %d, %s)" % (js(q), ", ".join(js(o) for o in opts), ans, js(ex))
         for q, opts, ans, ex in EN]
block = ",\n".join(lines)

p = 'index.html'
s = open(p, encoding='utf-8').read()
end_marker = '        ];\n        hardQuestions.sort((a, b) => a.chapter - b.chapter).forEach'
end = s.index(end_marker)
start = s.index('const hardQuestions = [')
body = s[start:end]
assert 'H(10, ' not in body, 'chapter 10 questions already present'
s = s[:end].rstrip() + ",\n" + block + "\n" + s[end:]

old_mod = "                    { id: 9, title: 'Psychotic Disorders', label: 'Chap 6: Psychotic and Related Disorders' }"
new_mod = old_mod + ",\n                    { id: 10, title: 'Somatic Symptom Illnesses', label: 'Chap 8: Somatic Symptom Illnesses' }"
assert s.count(old_mod) == 1
s = s.replace(old_mod, new_mod)
open(p, 'w', encoding='utf-8').write(s)
print('chapter 10 questions added:', len(EN))
