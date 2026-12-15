# -*- coding: utf-8 -*-
"""Adds the 20 'Mood Disorders' questions (chapter 8) to the Mental Health bank."""

EN = [
 ("A patient exhibits elevated mood, grandiosity, and pressured speech for 5 consecutive days, remaining fully functional at work without requiring hospitalization. Which condition best fits this presentation?",
  ["Manic episode", "Bipolar I disorder", "Cyclothymic disorder", "Hypomanic episode"], 3,
  "A hypomanic episode needs at least 4 days of elevated mood with functioning that is changed but not markedly impaired, and no hospitalization."),
 ("A 32-year-old client has experienced chronic low-grade depressed mood, low self-esteem, and fatigue for 3 years without a single 2-month symptom-free interval, never meeting full MDD criteria. What is the diagnosis?",
  ["Persistent depressive disorder", "Major depressive disorder", "Cyclothymic disorder", "Bipolar II disorder"], 0,
  "Persistent depressive disorder is a chronic depressed mood present on most days for at least 2 years, with no symptom-free interval longer than 2 months."),
 ("Which endocrine abnormality, present in 5-10% of depressed patients, must be corrected before expecting an optimal therapeutic response to antidepressants?",
  ["Decreased serum cortisol", "Low parathyroid hormone", "Elevated TSH levels", "Suppressed pituitary prolactin"], 2,
  "Elevated TSH points to hypothyroidism, which is found in 5-10% of depressed patients and must be treated before antidepressants can work well."),
 ("A patient with Major Depressive Disorder exhibits significant weight loss, insomnia, psychomotor agitation, and fatigue for 3 weeks, but denies sadness and maintains full interest in hobbies. Why is MDD ruled out?",
  ["Duration is under one month", "Core symptoms are absent", "Psychomotor retardation is missing", "Suicidal ideation is absent"], 1,
  "MDD requires at least one core symptom, depressed mood or loss of interest; here both are absent, so the diagnosis is not met."),
 ("According to psychodynamic theory, a depressed patient who feels dominated by an excessively harsh internal critic leading to profound worthlessness is experiencing which phenomenon?",
  ["Mania as a defense", "Insecure attachment", "Anger turned inward", "Punitive superego"], 3,
  "The punitive superego is the harsh internal critic of psychodynamic theory that attacks the self and produces profound worthlessness in depression."),
 ("Which neurotransmitter alteration is specifically noted to decrease during depressive episodes while surging during manic episodes to alter alertness and energy?",
  ["Norepinephrine", "Acetylcholine", "GABA", "Glutamate"], 0,
  "Norepinephrine falls in depression and rises in mania, changing alertness, energy and activity level."),
 ("A 15-year-old adolescent presents with alternating periods of sub-threshold hypomanic symptoms and mild depressive symptoms. What is the minimum duration required to diagnose Cyclothymic Disorder in this patient?",
  ["Six months", "Two years", "One year", "Four weeks"], 2,
  "In children and adolescents cyclothymic disorder needs at least 1 year of these alternating symptoms, while adults need 2 years."),
 ("A patient presents each April with severe insomnia, decreased appetite, and noticeable weight loss that resolves by autumn. Which subtype and primary treatment apply?",
  ["Winter SAD; SSRIs", "Spring-onset SAD; Light therapy", "PMDD; Mood stabilizers", "Dysthymia; ECT"], 1,
  "Symptoms that recur in spring and resolve by autumn indicate spring-onset seasonal affective disorder, treated mainly with light therapy."),
 ("An 8-year-old child displays severe, chronic irritability and frequent, explosive temper outbursts at home and school. Which disorder is specifically characterized by onset before age 10?",
  ["Cyclothymic disorder", "Bipolar I disorder", "Persistent depressive disorder", "Disruptive mood dysregulation disorder"], 3,
  "Disruptive mood dysregulation disorder is defined by severe chronic irritability and temper outbursts with onset before age 10."),
 ("A client with severe depression who has been withdrawn and agitated for weeks suddenly appears serene, calm, and begins giving away prized personal items. What does this clinical shift indicate?",
  ["Imminent suicide risk", "Rapid antidepressant response", "Transition to hypomania", "Resolution of internal conflict"], 0,
  "Sudden calm and giving away possessions in a depressed client often means the decision to die is made, which signals imminent suicide risk."),
 ("Which intervention is the highest priority for a client admitted in an acute manic phase displaying hyperactivity, intrusiveness, and poor fluid intake?",
  ["Encourage group therapy", "Explore childhood trauma", "Provide small, frequent meals", "Assign complex daily tasks"], 2,
  "In acute mania the priority is physical safety and nutrition, so small, frequent, high-calorie meals and fluids are given; groups and insight work wait."),
 ("Which psychotherapy specifically targets relationship disputes, grief, and role transitions rather than correcting cognitive distortions?",
  ["Cognitive behavioral therapy", "Interpersonal therapy", "Psychodynamic therapy", "Behavioral modification"], 1,
  "Interpersonal therapy works on grief, role transitions, role disputes and social deficits, not on cognitive distortions."),
 ("A young adult engages in repetitive skin cutting to relieve intense emotional distress, explicitly denying any desire or intent to die. How is this behavior accurately classified?",
  ["Suicidal gesture", "Cyclothymic acting out", "Postpartum psychosis", "Non-suicidal self-injury"], 3,
  "Non-suicidal self-injury is deliberate self-harm done to relieve distress, without intent to die."),
 ("Which neuroendocrine finding is documented in roughly 40% of individuals suffering from major depression, particularly among the elderly?",
  ["Hypercortisolemia", "Hypocortisolemia", "Suppressed TSH", "Insulin resistance"], 0,
  "About 40% of depressed people, especially older adults, show hypercortisolemia from overactivity of the hypothalamic-pituitary-adrenal axis."),
 ("Twin studies reveal that monozygotic twins exhibit a significantly higher concordance rate for mood disorders compared to dizygotic twins. By what magnitude is this rate higher?",
  ["Five- to sixfold", "Tenfold", "Two- to fourfold", "Equal rates"], 2,
  "Concordance in monozygotic twins is about two to four times that of dizygotic twins, which supports a genetic contribution."),
 ("Which epidemiological pattern accurately contrasts suicidal behavior between men and women?",
  ["Women die more often", "Men die more often", "Men attempt more often", "Both attempt equally"], 1,
  "Women attempt suicide more often, but men die by suicide more often because they use more lethal methods."),
 ("A client with a history of one major depressive episode and two distinct hypomanic episodes, but zero full manic episodes, meets the diagnostic criteria for which condition?",
  ["Bipolar I disorder", "Cyclothymic disorder", "Major depressive disorder", "Bipolar II disorder"], 3,
  "Bipolar II disorder is at least one major depressive episode plus at least one hypomanic episode, with no full manic episode."),
 ("Which mood stabilizer is classified as a standard salt rather than an anticonvulsant when managing bipolar disorder?",
  ["Lithium carbonate", "Valproic acid", "Carbamazepine", "Lamotrigine"], 0,
  "Lithium carbonate is the standard mood-stabilizing salt; valproate, carbamazepine and lamotrigine are anticonvulsants used as mood stabilizers."),
 ("When initiating a therapeutic relationship with a severely depressed, psychomotor-retarded patient, what is the most appropriate initial nursing approach?",
  ["Demand verbalization of feelings", "Complete all ADLs for them", "Spend non-demanding time", "Challenge negative thoughts immediately"], 2,
  "Start with brief, non-demanding presence; demanding talk or challenging thoughts early increases pressure and reinforces worthlessness."),
 ("Which somatic therapy involves inducing a brief, controlled seizure under general anesthesia to rapidly alter brain neurochemistry in suicidal or refractory depression?",
  ["Transcranial magnetic stimulation", "Electroconvulsive therapy", "Vagus nerve stimulation", "Phototherapy"], 1,
  "Electroconvulsive therapy induces a brief controlled seizure under anesthesia and is used for severe, suicidal or refractory depression."),
]

assert len(EN) == 20
for q in EN:
    assert len(q[1]) == 4 and 0 <= q[2] <= 3


def js(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'


lines = ["            H(8, %s, [%s], %d, %s)" % (js(q), ", ".join(js(o) for o in opts), ans, js(ex))
         for q, opts, ans, ex in EN]
block = ",\n".join(lines)

p = 'index.html'
s = open(p, encoding='utf-8').read()
end_marker = '        ];\n        hardQuestions.sort((a, b) => a.chapter - b.chapter).forEach'
end = s.index(end_marker)
start = s.index('const hardQuestions = [')
body = s[start:end]
assert 'H(8, ' not in body, 'chapter 8 questions already present'
s = s[:end].rstrip() + ",\n" + block + "\n" + s[end:]

old_mod = "                    { id: 7, title: 'Anxiety Disorders', label: 'Chap 4: Anxiety Disorders' }"
new_mod = old_mod + ",\n                    { id: 8, title: 'Mood Disorders', label: 'Chap 5: Mood Disorders and Related Disorders' }"
assert s.count(old_mod) == 1
s = s.replace(old_mod, new_mod)
open(p, 'w', encoding='utf-8').write(s)
print('chapter 8 questions added:', len(EN))
