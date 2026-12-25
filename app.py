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

def path_dot(steps):
    d = ['digraph P {rankdir=BT; node [shape=box, style="rounded,filled", fillcolor="#A8D08D"]; edge [color="#7A5230", penwidth=3, arrowhead=none];']
    for i, s in enumerate(steps):
        d.append(f'n{i} [label="{s}"];')
        if i: d.append(f"n{i-1} -> n{i};")
    return "\n".join(d) + "}"

st.title("🌳 Jibon Brikkho")
st.write("Root e purbopurush, majhe ami, ar protita decision e notun branch.")
full, choice = st.tabs(["Shob pesha", "Amar decision"])

with full:
    pick = st.selectbox("Kon branch dekhbe?", ["Puro gach"] + list(TREE))
    shown = list(TREE) if pick == "Puro gach" else [pick]
    st.graphviz_chart(tree_dot(shown), width="content" if pick == "Puro gach" else "stretch")
    st.caption("Boro gach ta pashe scroll kore ba fullscreen e dekho.")

with choice:
    st.subheader("Ami ki doctor hobo?")
    ssc = st.radio("SSC te kon group?", ["Science", "Business", "Humanities"])
    hsc = st.radio("HSC te kon group?", ["Science (Biology shoho)", "Onno group"])
    study = st.radio("Bhalo kore porashona?", ["Hae", "Na"])
    exam = st.radio("Medical admission test", ["Pass o chance", "Chance hoyni"])
    steps = ["Ami", f"SSC: {ssc}", f"HSC: {hsc}"]
    ok = ssc == "Science" and hsc.startswith("Science") and study == "Hae" and exam == "Pass o chance"
    steps += ["MBBS / BDS", "Doctor"] if ok else ["Onno branch"]
    steps.append("Mrittyu")
    st.graphviz_chart(path_dot(steps))
    if ok:
        st.success("Doctor howar poth khola.")
    else:
        st.info("Ei poth e doctor hocche na, kintu onno onek branch khola ache.")
