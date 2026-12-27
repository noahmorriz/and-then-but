import sys; from prompts import DEV,TEST,GUARD
P={**DEV,**TEST,**GUARD}
TAIL="\n\nWrite this yourself from what is above. No web pages are needed. Your report is the finished piece only, with nothing before or after it."
def wrap(k,arm="none",skill="",line=""):
    t=P[k]+TAIL
    if arm=="none": return t
    if arm=="line": return line+"\n\n"+t
    return "Use this skill for the task below.\n\n<skill>\n"+skill+"\n</skill>\n\n<task>\n"+P[k]+"\n</task>"+TAIL
if __name__=="__main__": print(wrap(sys.argv[1]))
