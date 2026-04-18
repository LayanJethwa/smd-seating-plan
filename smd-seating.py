responses = {
  "Alastair Stevenson": ["Shravan Rosh Rajendran", "Daniel Cave"],
  "Alena Parsons": ["Genevieve Gilmore", "Dylan Read", "Milena Dharmadasa", "Sai-Isha Patel", "Sophie Perez"],
  "Alex Vermaak": ["Sam Chung", "George Hannam", "Tiernan Maguire", "Siya Rao", "Eva Lloyd", "Lara Gamble", "An Vu"],
  "Amelia Higginbottom": ["Layan Jethwa"],
  "An Vu": ["Lara Gamble", "Helena Willmott", "Sam Chung", "Alex Vermaak", "Ellen Simpson", "Eva Lloyd", "Siya Rao"],
  "Anelise Dlamini": ["Helena Willmott", "Eva Lloyd", "Sai-Isha Patel", "Siya Rao"],
  "Annie Stevens": ["Emily Eraut", "Chloe Preston-Greaves"],
  "Asha Cooper": ["Emily Eraut", "Annie Stevens", "Ellie Simpson", "Drew Palmer", "Chloe Preston-Greaves"],
  "Benjamin Lavene": ["Alastair Stevenson", "Annie Stevens"],
  "Chloe Preston-Greaves": ["Emily Eraut", "Annie Stevens", "Drew Palmer"],
  "Christopher Reeves": ["Robin Andrews", "Oliver Brennan"],
  "Daniel Bowe": ["Henry Smail", "James Wright"],
  "Diya Vidyasakar": ["Milena Dharmadasa"],
  "Drew Palmer": ["Chloe Preston-Greaves", "Emily Eraut", "Annie Stevens"],
  "Dylan Read": ["Genevieve Gilmore", "Hugo Janes", "Sophie Perez", "Alena Parsons"],
  "Edward Black": ["James Wright", "Layan Jethwa", "Jacob Riddleston", "Freddie Swann", "Ewan McKittrick", "Shey Shah-Thakerar"],
  "Emily Eraut": ["Annie Stevens", "Chloe Preston-Greaves", "Asha Cooper", "Meghna Sunkara", "Ellie Simpson", "Drew Palmer"],
  "Eva Lloyd": ["Siya Rao", "An Vu", "Alex Vermaak", "George Hannam", "Tiernan Maguire", "Lara Gamble", "Helena Willmott", "Anelise Dlamini"],
  "Genevieve Gilmore": ["Alena Parsons", "Dylan Read", "Sophie Perez", "Hugo Janes", "Maisie Fryer"],
  "George Hannam": ["Alex Vermaak", "Sam Chung"],
  "Gigi Law": [],
  "Helena Willmott": ["Sai-Isha Patel", "Anelise Dlamini", "An Vu", "Eva Lloyd", "Siya Rao", "Lara Gamble"],
  "Henry Smail": ["James Wright", "Layan Jethwa", "Daniel Bowe", "Zaki Esson", "Christopher Reeves", "Robin Andrews", "Jeremy Tam", "Tiernan Maguire", "Oliver Brennan"],
  "Isobel Mooney": ["Holly Hutchinson"],
  "Jacob Riddleston": [],
  "James Wright": [],
  "Jeremy Tam": ["James Wright", "Gigi Law"],
  "Lara Gamble": ["An Vu", "Helena Willmott", "Eva Lloyd", "Sam Chung", "Alex Vermaak"],
  "Layan Jethwa": ["James Wright", "Henry Smail", "Morris Walker", "Alastair Stevenson", "Josh Cox", "Zaki Esson"],
  "Lucy McDonald": ["Natalie French", "Tiyani Chauhan", "Sophie Perez"],
  "Maisie Fryer": ["Sophie Perez", "Lucy McDonald"],
  "Milena Dharmadasa": ["Diya Vidyasakar", "Alena Parsons", "Amelia Higginbottom"],
  "Miller Waters": ["Jacob Riddleston"],
  "Morris Walker": ["Robin Andrews", "Layan Jethwa", "Genevieve Gilmore", "Alena Parsons", "An Vu", "James Wright", "Christopher Reeves"],
  "Natalie French": ["Lucy McDonald"],
  "Oliver Brennan": ["Christopher Reeves", "Robin Andrews"],
  "Ritesh Mistry": ["Sahil Joshi", "Layan Jethwa", "Shravan Rosh Rajendran", "Dhian Shah"],
  "Robin Andrews": ["Christopher Reeves", "Oliver Brennan"],
  "Saif Khan": ["Freddie Swann", "Shey Shah-Thakerar", "Ewan McKittrick"],
  "Sai-Isha Patel": ["Helena Willmott", "An Vu", "Anelise Dlamini", "Eva Lloyd"],
  "Sam Chung": ["Alex Vermaak", "Tiernan Maguire", "Eva Lloyd", "Lara Gamble", "Siya Rao", "George Hannam", "An Vu"],
  "Shravan Rosh Rajendran": ["Layan Jethwa", "Sahil Joshi", "Ritesh Mistry"],
  "Siya Rao": ["Eva Lloyd", "An Vu", "Alex Vermaak", "George Hannam", "Tiernan Maguire", "Lara Gamble", "Helena Willmott", "Anelise Dlamini"],
  "Sophie Perez": ["Maisie Fryer", "Tiyani Chauhan", "Lucy McDonald", "Genevieve Gilmore", "Alena Parsons", "Milena Dharmadasa", "Natalie French"],
  "Tiernan Maguire": ["Sam Chung", "Alex Vermaak"],
  "William Barbour": ["Jacob Riddleston", "Miller Waters"],
  "Zaki Esson": ["Hugo Janes", "Alex Kirke", "Morris Walker"]
}

from pyvis.network import Network

responders = set(responses.keys())
mentioned = {name for friends_list in responses.values() for name in friends_list}
everyone = responders | mentioned

def get_initials(name):
    return "".join([part[0].upper() for part in name.split() if part])

net = Network(height="800px", width="100%", bgcolor="#ffffff", font_color="black", cdn_resources="remote")

net.set_options("""
{
  "physics": {
    "enabled": true,
    "forceAtlas2Based": {
      "gravitationalConstant": -150,
      "centralGravity": 0.01,
      "springLength": 100,
      "springStrength": 0.1,
      "avoidOverlap": 1
    },
    "solver": "forceAtlas2Based",
    "stabilization": {
      "enabled": true,
      "iterations": 1000,
      "updateInterval": 50,
      "fit": true
    }
  },
  "nodes": {
    "font": {
      "size": 100,
      "min": 100,
      "max": 100
    }
  },
  "interaction": {
    "dragNodes": true,
    "hideEdgesOnDrag": false,
    "hideNodesOnDrag": false
  }
}
""")

for person in everyone:
    initials = get_initials(person)
    if person in responses:
        net.add_node(person, label=initials, title=person, shape="circle",margin=20,
        font={'size': 80, 'color': 'white', 'face': 'arial'}, color='#7289da')
    else:
        net.add_node(person, label=initials, title=person, shape="circle",margin=20,
        font={'size': 80, 'color': 'white', 'face': 'arial'}, color="#87da72")

edges = set()

for person, friends in responses.items():
    for friend in friends:
        edge_key = tuple(sorted((person, friend)))
        if edge_key not in edges:
            is_mutual = person in responses.get(friend, [])
            if is_mutual:
                net.add_edge(person, friend, color="#ff0000", width=5)
            else:
                net.add_edge(person, friend, color="#000000")
            edges.add(edge_key)

#net.barnes_hut(gravity=-8000, central_gravity=0.3, spring_length=200)
net.write_html("seating_plan_interactive.html")

with open("seating_plan_interactive.html", "a") as f:
    f.write("<script type='text/javascript'>network.on('stabilizationIterationsDone', function() { network.setOptions( { physics: false } ); });</script>")