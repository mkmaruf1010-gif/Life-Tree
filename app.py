import streamlit as st

st.set_page_config(page_title="Jibon Brikkho", page_icon="🌳", layout="wide")

# branch: (porashonar poth, [occupation groups]) based on ILO ISCO-08
TREE = {
 "Manager": ("Degree + ovigyota", ["CEO, MP, uchcho kormokorta","Admin, HR, marketing manager","Production, school manager","Hotel, dokan manager"]),
 "Professional": ("Sadharonoto degree", ["Scientist, engineer, architect","Doctor, nurse, pharmacist","Shikkhok, professor","Accountant, finance expert","Programmer, network expert","Lawyer, lekhok, shilpi"]),
 "Technician": ("Diploma / training", ["Engineering, lab technician","Medical technician","Broker, office supervisor","Legal, sports, culture assistant","IT support, broadcast"]),
 "Office kaj": ("HSC / graduation", ["Data entry, secretary","Receptionist, teller","Hisab, stock clerk","File, record clerk"]),
 "Seba o bikroy": ("SSC / HSC + training", ["Cook, waiter, beautician","Salesman, cashier","Child care, caregiver","Police, fire, guard"]),
 "Krishi, bon, mach": ("Ovigyota / training", ["Fosol o poshu khamari","Bon o mach er kaj","Poribar er jonno chash"]),
 "Karigor": ("Hate-kolome training", ["Rajmistri, plumber, painter","Welder, mechanic","Hostoshilpo, printing","Electrician, electronics","Khabar, kath, darji"]),
 "Machine o gari": ("Training / license", ["Factory machine operator","Assembler","Driver, nabik, crane operator"]),
 "Sadharon sromik": ("Short training", ["Cleaner, grihokormi","Krishi sromik","Construction, loading","Kitchen helper","Hawker, street service","Porishkar kormi, onnanno"]),
 "Armed forces": ("Bahini er niyog", ["Commissioned officer","Non-commissioned officer","Sainik o onnanno rank"]),
}

def tree_dot(branches):
    d = ['digraph G {rankdir=BT; bgcolor="#F3F8F1"; nodesep=0.2; ranksep=0.6;',
         'node [shape=box, style="rounded,filled", fontname="Arial", color="#5B3A1E"];',
         'edge [color="#7A5230", penwidth=2, arrowhead=none];',
         'old [label="Purbopurush", fillcolor="#E8D3B0"]; par [label="Baba-Ma", fillcolor="#E8D3B0"];',
         'me [label="AMI\\n(amar decision)", fillcolor="#F4C542", fontsize=20];',
         'old -> par [penwidth=10]; par -> me [penwidth=8];']
    for i, name in enumerate(branches):
        study, jobs = TREE[name]
        d.append(f'b{i} [label="{name}\\n{study}", fillcolor="#C99A6B"]; me -> b{i} [penwidth=5];')
        for j, job in enumerate(jobs):
            n = f"j{i}_{j}"
            d.append(f'{n} [label="{job}", fillcolor="#A8D08D"]; b{i} -> {n};')
            d.append(f'x{n} [label="Mrittyu", fillcolor="#D9D9D9", fontsize=10]; {n} -> x{n} [style=dashed];')
    return "\n".join(d) + "}"

# Protita choice: (ki hobe, porer option gulo)
def end(msg): return (msg, {})
def jobs(*names): return {n: end(f"Tumi {n} hote parbe.") for n in names}
RETRY = {"Abar cheshta korbo": end("Poroborti sujog e prostuti niye abar porikkha, niyom o somoy dekhe nao."),
         "Onno subject porbo": ("BSc ba onno degree.", jobs("Scientist", "Teacher", "BCS officer")),
         "Skill shikhbo": ("Training niye kaj.", jobs("Freelancer", "Technician", "Uddokta"))}
def admission(course, *names):
    return (f"{course} admission test dite hobe.", {
        "Chance pelam": (f"{course} porbe.", jobs(*names)),
        "Chance holo na": ("Ek poth bondho, kintu gach shesh na.", RETRY)})
START = ("SSC te kon group nibe?", {
 "Science": ("HSC te ki korbe?", {
   "Science, bhalo porashona": ("Ekhon kon dike jabe?", {
       "Medical": admission("MBBS / BDS", "Doctor", "Dentist"),
       "Engineering": admission("BSc Engineering", "Engineer"),
       "Science / Geography": ("BSc porbe.", jobs("Researcher", "GIS analyst", "Teacher"))}),
   "Porashona thik moto korbo na": ("Result kharap hote pare.", RETRY)}),
 "Business": ("HSC er por BBA / Accounting.", jobs("Banker", "Accountant", "Manager", "Uddokta")),
 "Humanities": ("HSC er por degree.", jobs("Lawyer", "Journalist", "Teacher", "BCS officer")),
 "Porashona charbo, kaj shikhbo": ("Training ba ovigyota.", jobs("Electrician", "Driver", "Krishok", "Shilpi"))})

def walk(path):
    node, q = START, 'digraph P {rankdir=BT; bgcolor="#F3F8F1"; node [shape=box, style="rounded,filled", fontname="Arial"]; edge [color="#7A5230", arrowhead=none];'
    q += 'n0 [label="Purbopurush > Baba-Ma > AMI", fillcolor="#F4C542"];'
    for i in range(len(path) + 1):
        options = node[1]
        for k, name in enumerate(options):
            chosen = i < len(path) and path[i] == name
            nid = f"n{i+1}" if chosen else f"o{i}_{k}"
            q += f'{nid} [label="{name}", fillcolor="{"#A8D08D" if chosen else "#E6E6E6"}"]; n{i} -> {nid} [penwidth={6 if chosen else 1}];'
        if i < len(path):
            node = options[path[i]]
    if not node[1]:
        q += f'd [label="Mrittyu", fillcolor="#BBBBBB"]; n{len(path)} -> d [style=dashed];'
    return node, q + "}"

st.title("🌳 Jibon Brikkho")
st.write("Poth bechhe nao, dekho ki hoy.")
choice, full = st.tabs(["Amar poth", "Shob pesha"])

with choice:
    path = st.session_state.setdefault("path", [])
    node, dot = walk(path)
    msg, options = node
    st.subheader(msg)
    for name in options:
        st.button(name, key=f"{len(path)}_{name}", on_click=path.append, args=(name,))
    if not options:
        st.success("Ei branch er porer kotha tomar porisrom o sujog er upor. Sheshe mrittyu, sob branch e constant.")
    if path:
        st.button("Ek dhap pichone", on_click=path.pop)
        st.button("Shuru theke", on_click=path.clear)
    st.graphviz_chart(dot, width="stretch")

with full:
    pick = st.selectbox("Kon branch dekhbe?", ["Puro gach"] + list(TREE))
    shown = list(TREE) if pick == "Puro gach" else [pick]
    st.graphviz_chart(tree_dot(shown), width="content" if pick == "Puro gach" else "stretch")
