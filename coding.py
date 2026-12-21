# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 3: coded scores (0/1/2) with an evidence phrase per score.
# FINAL agreed scores after independent double coding (coder 1: A. Armein; coder 2: Michael)
# and reconciliation of 20 disagreements on 21 Dec 2026. Coder 1's pre-reconciliation scores
# are kept in coding_coder1.py and used only by 05_reliability.py.
# C = version in force 17 Dec 2026 (commit f6b9719f); PRE = 28 Dec 2025 (commit 2fed4c21).
# scores: indicator -> (score, evidence phrase found in doc, note)
C = {
"OpenAI": {"A1":(2,"reproduce the likeness of any person without express consent"),"A2":(2,"sexual violence or non-consensual intimate content"),"A3":(1,"without their consent in ways that could confuse authenticity"),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(1,"use the reporting tools within Playground"),"C2":(1,"content moderation process and complaint procedures"),"C3":(0,""),"C4":(0,""),
 "D1":(2,"suspend or terminate your access"),"D2":(1,"monitor and enforce"),"D3":(2,"must not intentionally remove or alter OpenAI-provided indicators of AI origin"),"E1":(2,"National Center for Missing and Exploited Children")},
"Google": {"A1":(1,"Impersonating an individual (living or dead) without explicit disclosure"),"A2":(2,"Facilitates non-consensual intimate imagery"),"A3":(1,"Impersonating an individual (living or dead) without explicit disclosure"),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(1,"many of our services allow you to"),"C2":(2,"If we act on a report of abuse"),"C3":(0,""),"C4":(1,"If we act on a report of abuse"),
 "D1":(2,"Google may suspend or terminate your access"),"D2":(1,"safety features to block harmful content"),"D3":(1,"Misrepresenting the provenance of generated content"),"E1":(1,"applicable laws")},
"xAI": {"A1":(1,"Violating a person’s privacy or their right to publicity"),"A2":(2,"Depicting likenesses of persons in a pornographic manner"),"A3":(0,""),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(2,"You can report violative content to xAI directly"),"C2":(1,"Report Issue"),"C3":(0,""),"C4":(2,"xAI’s handling of reports"),
 "D1":(2,"We may terminate or suspend your access"),"D2":(1,"respect our guardrails"),"D3":(1,"disclose your use of AI assistance"),"E1":(2,"Digital Services Act")},
"Microsoft": {"A1":(2,"of other people (e.g. “deepfakes”) without their permission"),"A2":(1,"create or share adult content"),"A3":(2,"create or edit images, voice, or video of other people"),
 "B1":(1,"religious or philosophical beliefs"),"B2":(0,""),"B3":(0,""),"C1":(0,""),"C2":(0,""),"C3":(0,""),"C4":(0,""),
 "D1":(2,"suspend, or permanently revoke your access"),"D2":(1,"We may block, restrict, or remove your Prompts"),"D3":(2,"content credentials or other marks"),"E1":(1,"Unless prohibited by law")},
"Mistral AI": {"A1":(1,"privacy or personality rights"),"A2":(0,""),"A3":(0,""),
 "B1":(1,"origin, ethnicity, religion, gender"),"B2":(0,""),"B3":(1,"origin, ethnicity, religion, gender"),"C1":(2,"by sending an email at support@mistral.ai"),"C2":(1,"access the reported content"),"C3":(0,""),"C4":(1,"access the reported content"),
 "D1":(2,"suspend or terminate your Mistral AI"),"D2":(1,"Output filters"),"D3":(0,""),"E1":(2,"Regulation (EU) 2024/1689")},
"Perplexity": {"A1":(1,"invasive of privacy or publicity rights"),"A2":(1,"pornographic or exploitative content"),"A3":(1,"disinformation or manipulative content"),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(0,""),"C2":(0,""),"C3":(0,""),"C4":(0,""),
 "D1":(2,"suspension or termination"),"D2":(1,"safety filters"),"D3":(2,"Remove watermarks, metadata"),"E1":(2,"European Union’s AI Act")},
"Alibaba (Qwen)": {"A1":(1,"rights to privacy or portrait/reputation"),"A2":(0,""),"A3":(1,"portrait/reputation"),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(0,""),"C2":(0,""),"C3":(0,""),"C4":(0,""),
 "D1":(2,"Termination, Suspension"),"D2":(1,"safeguards or security mitigations"),"D3":(1,"falsely representing AI-generated output as human-generated"),"E1":(1,"competent authorities")},
"Midjourney": {"A1":(1,"imagery of real people, famous or otherwise"),"A2":(2,"sexualized images of real people"),"A3":(1,"manipulate images of real people"),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(1,"you can report it"),"C2":(1,"investigate complaints or reported violations"),"C3":(0,""),"C4":(1,"investigate complaints or reported violations"),
 "D1":(2,"terminate Your access"),"D2":(1,"will block some text and image inputs automatically"),"D3":(0,""),"E1":(1,"law enforcement")},
"Stability AI": {"A1":(1,"impersonation of others without consent"),"A2":(2,"non-consensual intimate imagery (NCII)"),"A3":(1,"impersonation of others without consent"),
 "B1":(1,"religious or philosophical beliefs"),"B2":(0,""),"B3":(0,""),"C1":(1,"please report it to us"),"C2":(1,"may be removed by either the trainer or Stability"),"C3":(0,""),"C4":(0,""),
 "D1":(2,"suspend or terminate your access"),"D2":(1,"Circumvention of Our Safeguards"),"D3":(2,"watermark, content credential, provenance information"),"E1":(1,"law enforcement requests")},
"Civitai": {"A1":(2,"based on the likeness of real people"),"A2":(2,"non-consensual intimate imagery"),"A3":(2,"based on the likeness of real people"),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(1,"standard reporting mechanism"),"C2":(1,"alleged to violate the rights of third parties"),"C3":(0,""),"C4":(1,"Reporting and Appeals"),
 "D1":(2,"suspend or terminate your Account"),"D2":(1,"content filter"),"D3":(2,"watermark"),"E1":(1,"applicable law")},
"Replicate": {"A1":(1,"data privacy rights"),"A2":(2,"non-consensual nudity"),"A3":(0,""),
 "B1":(1,"sexual identity or orientation, or religion"),"B2":(0,""),"B3":(1,"based on gender"),"C1":(1,"promptly report such violations to Replicate"),"C2":(0,""),"C3":(0,""),"C4":(0,""),
 "D1":(2,"Replicate may suspend, terminate"),"D2":(0,""),"D3":(0,""),"E1":(1,"law enforcement request")},
"fal": {"A1":(1,"privacy rights"),"A2":(0,""),"A3":(0,""),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(0,""),"C2":(0,""),"C3":(0,""),"C4":(0,""),
 "D1":(2,"terminate or suspend your access"),"D2":(0,""),"D3":(0,""),"E1":(1,"applicable law")},
"Together AI": {"A1":(0,""),"A2":(1,"constitutes pornography"),"A3":(1,"libelous"),
 "B1":(0,""),"B2":(0,""),"B3":(0,""),"C1":(0,""),"C2":(0,""),"C3":(0,""),"C4":(0,""),
 "D1":(2,"suspend your access"),"D2":(0,""),"D3":(0,""),"E1":(1,"DMCA")},
"Fireworks AI": {"A1":(2,"written consent of each and every identifiable natural person"),"A2":(1,"nudity or other sexually suggestive content"),"A3":(1,"impersonate another person"),
 "B1":(0,""),"B2":(0,""),"B3":(1,"sexist"),"C1":(0,""),"C2":(0,""),"C3":(0,""),"C4":(0,""),
 "D1":(2,"violat"),"D2":(0,""),"D3":(0,""),"E1":(1,"Applicable Law")},
}
CAT={"OpenAI":"Assistant","Google":"Assistant","xAI":"Assistant","Microsoft":"Assistant","Mistral AI":"Assistant","Perplexity":"Assistant","Alibaba (Qwen)":"Assistant","Midjourney":"Image platform","Stability AI":"Image platform","Civitai":"Image platform","Replicate":"Model hosting","fal":"Model hosting","Together AI":"Model hosting","Fireworks AI":"Model hosting"}
IND=["A1","A2","A3","B1","B2","B3","C1","C2","C3","C4","D1","D2","D3","E1"]
import copy
PRE=copy.deepcopy(C)
def setpre(p,**kw):
    for k,v in kw.items(): PRE[p][k]=(v,PRE[p][k][1])
setpre("OpenAI",D3=1)
setpre("xAI",C1=0,C2=0,C4=0)
setpre("Microsoft",A1=1,A2=1,A3=1,B1=0,C1=1,C2=1,D3=0)
setpre("Alibaba (Qwen)",A1=0,A2=1,D2=0,D3=0)
setpre("Stability AI",D3=1)
setpre("Civitai",A2=1,D3=0)
setpre("Replicate",C1=0)


# ---- Agreed scores after reconciliation (21 Dec 2026) ----
# Applied to the 17 Dec 2026 version (C) and, where the same wording was in force, to the 28 Dec 2025 version (PRE).
AGREED = {
 ("Alibaba (Qwen)","A3"):(0,""), ("Civitai","A3"):(1,"Impersonation of real individuals"),
 ("Fireworks AI","C2"):(1,"right (but not the obligation) to remove any User Content"),
 ("Fireworks AI","D2"):(1,"technological measures designed to prevent unauthorized or illegal use"),
 ("Google","C2"):(1,"take down some or all of that content"), ("Google","C4"):(0,""),
 ("Microsoft","C1"):(1,"use the Report a Concern page"), ("Microsoft","C2"):(1,"block, restrict, or remove your Prompts"),
 ("Midjourney","D3"):(1,"mislead recipients of the Assets about their nature or source"),
 ("Mistral AI","C4"):(0,""), ("Mistral AI","D3"):(1,"not represent that the Output was generated by a human"),
 ("OpenAI","D3"):(1,"indicators of AI origin (Prompt-to-Voice clause only)"),
 ("Perplexity","C2"):(1,"remove, screen, edit, or delete any of Your Content"),
 ("Replicate","A1"):(2,"uploading images of individuals via the Ideogram AI Model without their consent"),
 ("Replicate","A3"):(1,"impersonating another individual without consent"),
 ("Replicate","C2"):(1,"may remove your Community Models"),
 ("Replicate","D3"):(1,"misleading people into believing that the use of the Services or outputs are human-generated"),
 ("Together AI","A3"):(0,""),
}
PRE_KEEP = {("Microsoft","C2"), ("OpenAI","D3")}  # wording not in the 2025 version / PRE already at the agreed level
for (p, k), (v, e) in AGREED.items():
    C[p][k] = (v, e)
    if (p, k) not in PRE_KEEP:
        PRE[p][k] = (v, e)
