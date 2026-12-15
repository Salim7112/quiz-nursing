# -*- coding: utf-8 -*-
"""Adds the 20 'Psychotic Disorders' questions (chapter 9) to the Mental Health bank."""

EN = [
 ("A patient with schizophrenia maintains an immobile posture for hours, allowing the nurse to position their limbs into awkward angles that remain fixed like wax. How are this symptom and its overall category classified?",
  ["Echopraxia; Positive symptom", "Catatonia; Negative symptom", "Akathisia; Extrapyramidal effect", "Perseveration; Positive symptom"], 1,
  "Waxy flexibility with immobile posture is catatonia, a negative symptom of schizophrenia."),
 ("A 24-year-old male exhibits disorganized speech, auditory hallucinations, and flat affect continuously for 4 months without any prior psychiatric history. What is the most accurate diagnosis at this stage?",
  ["Schizophrenia", "Brief psychotic disorder", "Schizoaffective disorder", "Schizophreniform disorder"], 3,
  "Symptoms lasting more than 1 month but less than 6 months are diagnosed as schizophreniform disorder; schizophrenia needs 6 months."),
 ("Which epidemiological profile accurately reflects the typical age of onset for schizophrenia across genders?",
  ["Men: 25-35; Women: 15-25", "Men: 15-25; Women: 25-35", "Both genders peak after age 40", "Men: 35-45; Women: 15-20"], 1,
  "Schizophrenia starts earlier in men, typically 15-25 years, and later in women, typically 25-35 years."),
 ("A patient experiencing an acute exacerbation rapidly shifts from one unrelated topic to another in continuous, pressured speech, whereas another patient jumps between topics with barely any logical connection. How are these two thought disturbances distinguished?",
  ["Flight of ideas; Loose associations", "Perseveration; Alogia", "Ambivalence; Ideas of reference", "Echopraxia; Flat affect"], 0,
  "Flight of ideas is rapid pressured speech with shifting topics, while loose associations are disconnected ideas with little logical link."),
 ("A patient taking Haloperidol (Haldol) develops a sudden high fever, severe muscle rigidity, and autonomic instability. Which life-threatening reaction is occurring?",
  ["Tardive dyskinesia", "Acute dystonia", "Neuroleptic malignant syndrome", "Akathisia"], 2,
  "Fever, severe rigidity and autonomic instability after an antipsychotic are neuroleptic malignant syndrome, a medical emergency."),
 ("Which genetic risk profile is supported by family and twin studies in schizophrenia?",
  ["One affected parent yields 40% risk", "Identical twins have 40-50% risk", "Fraternal twins have 35-40% risk", "Both parents affected yields 15% risk"], 1,
  "Monozygotic twins show about 40-50% concordance, the strongest evidence for a genetic contribution."),
 ("A patient believes that a local news anchor's choice of necktie is a secret coded message directed specifically at them. Which positive symptom does this exemplify?",
  ["Persecutory delusion", "Somatic delusion", "Ideas of reference", "Erotomanic delusion"], 2,
  "Ideas of reference are beliefs that neutral events or objects carry a special personal meaning."),
 ("Which neuroanatomical finding is consistently documented on brain imaging of individuals with chronic schizophrenia?",
  ["Reduced brain ventricle size", "Enlarged frontal lobe volume", "Hyperactive prefrontal cortex", "Enlarged brain ventricles"], 3,
  "Chronic schizophrenia is linked with enlarged ventricles and reduced cortical volume on imaging."),
 ("A patient with schizophrenia reports hearing loud voices commanding them to harm their roommate. What is the nurse's immediate priority intervention?",
  ["Argue that the voices are unreal", "Ask about hallucination content", "Administer PRN anticholinergics", "Place the patient in seclusion"], 1,
  "First assess the content of the command hallucinations to judge the danger, then act to protect the patient and others."),
 ("Two isolated sisters share an identical, unshakable belief that neighbors are poisoning their water supply; after being separated for treatment, the younger, more submissive sister abandons the belief. What is this condition?",
  ["Schizotypal personality disorder", "Shared psychotic disorder", "Brief psychotic disorder", "Schizoaffective disorder"], 1,
  "Shared psychotic disorder (folie a deux) is a delusion transferred to a close, dependent person and often resolves when they are separated."),
 ("Which pharmacological mechanism explains why Atypical (Second-Generation) antipsychotics treat both positive and negative symptoms with fewer extrapyramidal side effects?",
  ["Selective D2 receptor stimulation", "Dopamine and serotonin blockade", "Pure GABA reuptake inhibition", "Acetylcholine receptor agonism"], 1,
  "Atypical antipsychotics block both dopamine D2 and serotonin 5-HT2A receptors, which helps negative symptoms and lowers extrapyramidal effects."),
 ("A patient receiving long-term chlorpromazine therapy develops involuntary, repetitive lip-smacking and tongue-protruding movements. How is this adverse effect classified?",
  ["Acute dystonia", "Parkinsonism", "Tardive dyskinesia", "Orthostatic hypotension"], 2,
  "Late, involuntary mouth and tongue movements after long-term antipsychotic use are tardive dyskinesia."),
 ("A client refuses oral antipsychotics due to poor insight, leading to repeated hospitalizations within 12 months. Which medication formulation specifically targets this barrier?",
  ["Short-acting oral benzodiazepines", "Long-acting injectable antipsychotics", "Sublingual first-generation tablets", "Daily anticholinergic prophylaxis"], 1,
  "Long-acting injectable antipsychotics give steady drug levels for weeks so adherence no longer depends on daily oral doses."),
 ("Which prognostic factor is associated with a significantly poorer long-term outcome in schizophrenia?",
  ["Sudden acute symptom onset", "High premorbid functioning", "Insidious gradual onset", "Late age at onset"], 2,
  "An insidious, gradual onset predicts a poorer outcome, whereas sudden onset, good premorbid function and later onset predict better outcome."),
 ("A patient expresses contradictory feelings of intense love and extreme hatred toward their mother simultaneously, leading to behavioral paralysis. Which hard symptom is demonstrated?",
  ["Ambivalence", "Anhedonia", "Avolition", "Apathy"], 0,
  "Ambivalence is the coexistence of opposite feelings toward the same object at the same time, which can block decision and action."),
 ("Which clinical feature differentiates Delusional Disorder from Schizophrenia?",
  ["Presence of persistent hallucinations", "Delusions lasting under one week", "Relatively preserved daily functioning", "Severe disorganized motor behavior"], 2,
  "In delusional disorder behavior and daily functioning are relatively preserved apart from the delusion, unlike schizophrenia."),
 ("A patient on Risperidone complains of dizziness when getting out of bed each morning and severe sunburn after brief outdoor walks. Which combined teaching points apply?",
  ["Rise slowly; use sunscreen", "Restrict fluids; wear dark glasses", "Increase salt; avoid exercise", "Take at morning; chew sugar gum"], 0,
  "Risperidone causes orthostatic hypotension and photosensitivity, so teach slow position changes and sun protection."),
 ("Which family dynamic, characterized by critical, hostile, or over-involved attitudes toward the patient, strongly predicts relapse within one year?",
  ["Therapeutic alliance", "High expressed emotion", "Premorbid functioning", "Insidious remission"], 1,
  "High expressed emotion, with criticism, hostility and over-involvement, predicts relapse and needs family education."),
 ("Roughly what percentage of individuals diagnosed with Schizotypal Personality Disorder eventually progress to develop full schizophrenia?",
  ["1%", "5%", "20%", "50%"], 2,
  "About 20% of people with schizotypal personality disorder later develop full schizophrenia."),
 ("A patient experiences full psychotic symptoms concurrently with a major depressive episode, as well as periods of delusions and hallucinations lasting over two weeks in the absence of prominent mood symptoms. What is the diagnosis?",
  ["Bipolar I with psychotic features", "Schizoaffective disorder", "Delusional disorder", "Major depressive disorder"], 1,
  "Schizoaffective disorder requires psychotic symptoms with concurrent mood episodes plus at least 2 weeks of psychosis without prominent mood symptoms."),
]

assert len(EN) == 20
for q in EN:
    assert len(q[1]) == 4 and 0 <= q[2] <= 3


def js(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'


lines = ["            H(9, %s, [%s], %d, %s)" % (js(q), ", ".join(js(o) for o in opts), ans, js(ex))
         for q, opts, ans, ex in EN]
block = ",\n".join(lines)

p = 'index.html'
s = open(p, encoding='utf-8').read()
end_marker = '        ];\n        hardQuestions.sort((a, b) => a.chapter - b.chapter).forEach'
end = s.index(end_marker)
start = s.index('const hardQuestions = [')
body = s[start:end]
assert 'H(9, ' not in body, 'chapter 9 questions already present'
s = s[:end].rstrip() + ",\n" + block + "\n" + s[end:]

old_mod = "                    { id: 8, title: 'Mood Disorders', label: 'Chap 5: Mood Disorders and Related Disorders' }"
new_mod = old_mod + ",\n                    { id: 9, title: 'Psychotic Disorders', label: 'Chap 6: Psychotic and Related Disorders' }"
assert s.count(old_mod) == 1
s = s.replace(old_mod, new_mod)
open(p, 'w', encoding='utf-8').write(s)
print('chapter 9 questions added:', len(EN))
