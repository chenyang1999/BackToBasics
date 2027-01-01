from pypdf import PdfReader, PdfWriter
from pathlib import Path as P
import sys
def stamp(src,out):
 lic=P('LICENSE').read_bytes()
 rd=PdfReader(src);wr=PdfWriter(clone_from=rd)
 wr.add_attachment("LICENSE.txt",lic)
 wr.add_metadata({'/License':'LicenseRef-MITNC-1.1','/Rights':'Copyright (c) 2027 chenyang1999 and BackToBasics contributors','/Source':'https://github.com/chenyang1999/BackToBasics'})
 wr.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True)
 wr.write(out)
 q=PdfReader(out)
 assert len(q.pages)==len(rd.pages) and q.attachments['LICENSE.txt'][0]==lic and len(q.named_destinations)==len(rd.named_destinations)
if __name__=='__main__': stamp(*sys.argv[1:])
