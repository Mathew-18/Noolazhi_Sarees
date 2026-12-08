"""Additional editorial sections shared by the static page generator."""
from html import escape

more_articles = [
    ("colours", "Choosing a blouse colour", "Palette study", "palette",
     "Rose, ivory and aubergine textile swatches beside a brass bangle", [
         ("Start with the smallest colour", "Lay the saree across a chair so you can see the body, border and pallu together. Pick out a colour that only appears in a small motif. Placing that shade at the sleeve brings a detail from the lower drape up towards the face."),
         ("Compare at a distance", "Fold two blouse options to roughly the width of a sleeve and place them beside the border. Step back a few paces. A match that looks exact in your hand may read as one continuous block from across a room."),
         ("Look in the light you will wear it in", "Take the pair to a window, then look again in the room where you plan to get ready. Compare the cloth directly. A phone photograph can shift a muted pink towards red or turn cream into white.")]),
    ("storing-a-saree", "After the last pleat", "Wardrobe notes", "care",
     "Folded ivory saree resting beside a cotton storage cloth", [
         ("Start with the care instructions", "Ask the boutique for instructions specific to the fibre, dyes and embellishments. Keep those instructions with the piece. If the finishing details are unclear, check before washing, pressing or applying a stain treatment."),
         ("Undo the drape slowly", "Place the saree on a clean surface while you remove pins and jewellery. Check the reverse of the border where a pin can disappear into a fold. Lift the pallu clear before pulling the body towards you."),
         ("Give the border a gentle fold", "When the saree is clean and completely dry, support the border as you fold the length. Avoid putting a tight crease across raised work. Choose a clean storage space where the piece can lie without weight pressing on its decoration.")])
]
guide_titles = {"borders":"Reading a border","shoulder":"The shape of a pallu","colours":"Choosing a blouse colour","storing-a-saree":"After the last pleat"}
practice = {
    "borders": ("Read a border at two distances", "texture", "Gold floral zari between deep red folds",
        [("Up close", "Look for the point where the floral field meets the plain body. A narrow dividing line can disappear inside a fold even when the wider pattern remains visible."),
         ("Across the room", "Hang the drape over a chair and step back. Notice whether your eye follows the hem or the shoulder first. Place jewellery away from the strongest line if you want that line to lead.")], "madder-and-gold"),
    "shoulder": ("Compare two ways to carry the same pallu", "sample3", "Fine silver lines tracing an indigo drape",
        [("For a seated gathering", "Start with a broad top fold. Sit in a chair of similar height to the one you expect to use and check where the loose end lands before securing your final drape."),
         ("For a day on your feet", "Try a narrower shoulder. Walk a few steps, turn, and carry your usual bag. If a strap pulls the pallu, move the bag to the other side or reset the folds.")], "midnight-line"),
    "colours": ("One green, two different sleeves", "sample2", "Green checks with a muted dark line",
        [("For a quieter pairing", "Use a plain blouse close to the lighter green of the checks. Seen together, the pieces read as one field of colour and the grid stays subtle."),
         ("For stronger contrast", "Bring the darker aubergine line into the sleeve. The same small checks become easier to see because your eye finds the colour a second time.")], "courtyard-check"),
    "storing-a-saree": ("Keep a small wardrobe record", "pallu", "Knotted tassels along an ivory saree edge",
        [("When the piece arrives", "Save the seller’s description, a photograph of the border, and the care guidance together. Note any tassels or raised work you will want to protect when folding."),
         ("Before its next outing", "Unfold the saree in good light. Check the edges, look for loose threads and identify where the fold lines fall. Ask for fabric-specific pressing advice if a crease needs attention.")], "monsoon-slate")
}

def extra_content(slug, catalogue, pic, link, eyebrow):
    def chapter(label, heading, content):
        return '<section class="section chapter">'+eyebrow(label)+'<h2>'+heading+'</h2>'+content+'</section>'
    def columns(items):
        return '<div class="reading-cols">'+''.join('<div><h3>'+h+'</h3><p>'+p+'</p></div>' for h,p in items)+'</div>'
    def panel(key,alt,label,title,notes,action):
        return '<section class="fieldnote">'+pic(key,alt)+'<div>'+eyebrow(label)+'<h2>'+title+'</h2>'+''.join('<h3>'+h+'</h3><p>'+p+'</p>' for h,p in notes)+action+'</div></section>'
    def mini(look):
        return '<a class="mini" href="'+look['slug']+'.html">'+pic(look['image'],look['alt'])+'<div>'+eyebrow('Sample look · '+look['mood'])+'<h3>'+escape(look['name'])+'</h3><p>'+escape(look['tone'])+'</p></div></a>'
    look=next((item for item in catalogue if item['slug']==slug),None)
    if look:
        swatches=''.join('<span><i style="background:'+colour+'"></i>'+escape(name)+'</span>' for name,colour in look.get('palette',[]))
        notes=[look[k] for k in ('pairing','drape') if k in look]
        guide=look.get('guide','borders')
        nearby=sorted((item for item in catalogue if item!=look),key=lambda item:item['mood']!=look['mood'])[:2]
        return (chapter('Colour & styling','Working with '+escape(look['tone'].lower()),'<div class="swatches">'+swatches+'</div>'+columns(notes)+link(guide+'.html',guide_titles[guide]))
                +chapter('From the lookbook','Compare the drapes','<div class="minigrid">'+''.join(mini(item) for item in nearby)+'</div>'))
    if slug=='story':
        return (panel('palette','Rose, ivory and plum textiles arranged side by side','Our eye for colour','A maroon of many shades.',
            [('Look at the fold','Maroon can look almost brown in the valley of a pleat and red where the cloth catches a window. That change is part of what draws us to sarees. A still photograph gives you one view. Seeing the same piece move gives you another.'),
             ('Look at the edge','The gold line around the Tamil name in our seal gives the maroon a boundary. We bring that same attention to our styling studies, whether the edge is a narrow selvedge or a broad woven band.')],link('colours.html','Read the palette study'))
          +chapter('At the boutique','Choosing a saree together',columns([
              ('Bring a reference','Start with a look whose colour or proportions appeal to you. Naming what you like about it gives the boutique more to work with than a photograph alone.'),
              ('Look at the actual piece','Ask to see the pallu opened out, the border beside the body, and the blouse piece if included. These views help you imagine how the saree will sit when worn.'),
              ('Plan the first wear','Mention the occasion and the type of drape you enjoy. Confirm the care instructions while the fabric details are still at hand.')])+link('contact.html','Start a conversation')))
    if slug=='shop':
        return panel('fold-study','Saffron fabric folded to show a maroon border','Choosing a look','Look past the first colour.',
            [('Consider the width','Compare the narrow silver line of Midnight Line with the copper band of Lotus & Copper. An edge that looks subtle when folded can occupy much of the shoulder once the pallu opens.'),
             ('Consider the rhythm','Checks, scattered motifs and tonal stripes each change as the fabric is pleated. Browse an individual study for its palette, blouse pairing and drape notes.')],link('borders.html','Learn to read a border'))
    if slug=='index':
        return chapter('From the catalogue','Two takes on a quiet evening','<p>Compare a leaf motif with a tonal stripe. Open either study for blouse colours, drape suggestions and a closer look at its palette.</p><div class="minigrid">'+''.join(mini(item) for item in catalogue if item['slug'] in ('night-garden','mulberry-shadow'))+'</div>')
    if slug=='journal':
        return chapter('A reading path','Where to begin',columns([
            ('You have a saree in mind','Start with the border study. Once you have decided how much of the pattern to show, the pallu guide helps you try the same choice while seated and walking.'),
            ('You already have the blouse','Start with the colour study and work backwards from the sleeve. Compare the blouse with the body of the saree as well as its edge before choosing an accessory.'),
            ('You are putting a piece away','Turn to the wardrobe notes after wearing. They take you from removing pins to keeping fabric-specific instructions with the saree.')]))
    if slug in practice:
        title,key,alt,notes,related=practice[slug]
        related_look=next((item for item in catalogue if item['slug']==related),None)
        action=link(related+'.html','Explore '+escape(related_look['name'])) if related_look else link('shop.html','Explore the catalogue')
        return panel(key,alt,'Try it with a saree',title,notes,action)
    if slug=='contact':
        questions=[
            ('How can I check the colour?', 'Ask for a daylight photograph of the actual saree with the body and border side by side. For a close blouse match, also ask how the seller would describe the shade in person.'),
            ('Is a blouse piece included?', 'Ask the boutique to confirm this for the specific saree. Request a photograph and measurements if you are planning a particular sleeve or neckline.'),
            ('Can I order a look in the editorial catalogue?', 'Each card marked Sample look is a styling reference. Give the boutique its name and ask to see current pieces with a similar palette or border.'),
            ('What should I confirm before paying?', 'Get the chosen piece, final price, any delivery charge, delivery estimate and applicable return terms confirmed together in your conversation.')]
        return (chapter('Prepare your enquiry','The details that help us find a match',columns([
            ('Your occasion','Tell us where you plan to wear the saree and whether you expect to sit, travel or move around during the day.'),
            ('Your preferences','Name the colours, border width and drape you like. If you have a budget in mind, share a comfortable range.'),
            ('Your reference','Include the name of an editorial look, then ask about actual pieces that share the detail you liked.')]))
            +chapter('Ordering questions','Before you decide','<div class="faq">'+''.join('<details><summary>'+q+'</summary><p>'+a+'</p></details>' for q,a in questions)+'</div>'))
    return ''

