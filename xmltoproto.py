import os

import bz2

import wikipedia_pb2 as wiki_pb

from absl import app
from absl import flags


import xml.etree.ElementTree as ET

FLAGS=flags.FLAGS
_INPUT_FILE = flags.DEFINE_string(
    "input_file", 
    'enwiki-latest-pages-articles-multistream.xml.bz2', 
    "Name of wikipedia xml file."
    )

_OUTPUT_FILE = flags.DEFINE_string(
    "output_file", 
    'enwiki-latest-parsed',
    "Name of .pb.bz2 file to write out."
    )

def read_file(filename):
    if 'bz2' in filename:
        file = bz2.open(filename, 'r')
    
    return ET.iterparse(file, events=('start','end'))

def process_one_file(inputfile, outputfile):
    
    os.makedirs(outputfile, exist_ok=True)

    it = read_file(inputfile)

    first = next(it)[1]

    xmlns = first.tag[:-len('mediawiki')]

    nslen = len(xmlns)

    count = 0

    part = 0

    output_filename = os.path.join(".", outputfile, f"part-{part:05d}.bz2")

    outfile = bz2.open(output_filename, 'wb')

    for ev, el in it:


        tag = el.tag[nslen:]

        print(ev, tag)

        if ev != 'end':
            continue
        
        if tag == 'page':

            count = count + 1

            page = wiki_pb.Page()

            

            break
            pass

        






def main(argv):
    del argv
    process_one_file(_INPUT_FILE.value, _OUTPUT_FILE.value)
    pass

if __name__ == '__main__':
    app.run(main)
    pass