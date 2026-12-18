import json
import os
import uuid
from pathlib import Path

import streamlit as st

# THIALLISSON STORE V1
# Configure STORE_PASSWORD em Streamlit Cloud > App > Settings > Secrets:
# STORE_PASSWORD = "sua_senha"

st.set_page_config(
    page_title="THIALLISSON STORE",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DATA_DIR = Path("data")
PROJECTS_FILE = DATA_DIR / "projects.json"
DATA_DIR.mkdir(exist_ok=True)

DEFAULT_PROJECTS = [
    {
        "id": "financeiro-pro",
        "name": "Financeiro Pro",
        "category": "Controle Financeiro",
        "description": "Sistema de organização financeira com entradas, saídas, empréstimos, gráficos e controle de dinheiro em espécie.",
        "url": "",
        "status": "Em desenvolvimento",
        "emoji": "💰",
        "image": "",
    },
    {
        "id": "gestao-coletores",
        "name": "Gestão de Coletores",
        "category": "Logística e Estoque",
        "description": "Controle de coletores, cadastro de equipamentos, estoque, movimentações, avarias, reparos e baixas.",
        "url": "",
        "status": "Em desenvolvimento",
        "emoji": "📦",
        "image": "",
    },
    {
        "id": "funcionarios-convidados",
        "name": "Funcionários e Convidados",
        "category": "Gestão Administrativa",
        "description": "Cadastro de funcionários e convidados, gerenciamento de informações e exportação para Excel.",
        "url": "",
        "status": "Em desenvolvimento",
        "emoji": "👥",
        "image": "",
    },
]


def load_projects():
    if not PROJECTS_FILE.exists():
        save_projects(DEFAULT_PROJECTS)
        return DEFAULT_PROJECTS.copy()
    try:
        data = json.loads(PROJECTS_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else DEFAULT_PROJECTS.copy()
    except (json.JSONDecodeError, OSError):
        return DEFAULT_PROJECTS.copy()


def save_projects(projects):
    PROJECTS_FILE.write_text(
        json.dumps(projects, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def is_authenticated():
    return st.session_state.get("authenticated", False)


def login_screen():
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] {
            background: radial-gradient(circle at top right, #172554 0, #0b1220 42%, #070b14 100%);
        }
        [data-testid="stHeader"] { background: transparent; }
        .login-wrap { max-width: 480px; margin: 9vh auto 0 auto; }
        .brand { text-align:center; font-size: 15px; letter-spacing: 5px;
                 color:#60a5fa; font-weight:800; }
        .brand-title { text-align:center; font-size: 38px; font-weight:900;
                       color:#f8fafc; margin: 8px 0 4px 0; }
        .brand-sub { text-align:center; color:#94a3b8; font-size:14px; margin-bottom:28px; }
        </style>
        <div class="login-wrap">
          <div class="brand">TH PROGRAMAÇÃO</div>
          <div class="brand-title">THIALLISSON STORE</div>
          <div class="brand-sub">Sua central privada de aplicativos</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    _, center, _ = st.columns([1, 1.25, 1])
    with center:
        with st.container(border=True):
            st.subheader("Acesso privado")
            st.caption("Digite sua senha para acessar seus projetos.")
            with st.form("login_form"):
                password = st.text_input("Senha de acesso", type="password")
                submitted = st.form_submit_button("Entrar", use_container_width=True)
            if submitted:
                expected = st.secrets.get("STORE_PASSWORD", os.getenv("STORE_PASSWORD", ""))
                if not expected:
                    st.error("A senha ainda não foi configurada. Configure STORE_PASSWORD nos Secrets do Streamlit.")
                elif password == expected:
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("Senha incorreta.")


def project_card(project):
    with st.container(border=True):
        image = project.get("image", "").strip()
        if image:
            st.image(image, use_container_width=True)
        else:
            st.markdown(
                f"""<div style="height:105px;border-radius:12px;
                background:linear-gradient(135deg,#172554,#1e3a8a,#0f172a);
                display:flex;align-items:center;justify-content:center;font-size:42px;">
                {project.get("emoji", "🧩")}</div>""",
                unsafe_allow_html=True,
            )
        st.markdown(f"### {project.get('name', 'Sem nome')}")
        st.caption(project.get("category", "Sem categoria"))
        st.write(project.get("description", ""))
        status = project.get("status", "Em desenvolvimento")
        st.caption(f"Status: {status}")
        url = project.get("url", "").strip()
        if url:
            st.link_button("Abrir aplicativo ↗", url, use_container_width=True)
        else:
            st.button("Link ainda não cadastrado", disabled=True,
                      key=f"nolink_{project['id']}", use_container_width=True)


def main_app():
    projects = load_projects()
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] { background:#0b1220; color:#f8fafc; }
        [data-testid="stHeader"] { background:rgba(11,18,32,.85); }
        .store-kicker { color:#60a5fa; font-size:12px; font-weight:800;
                        letter-spacing:4px; }
        .store-title { color:#f8fafc; font-size:34px; font-weight:900;
                       margin:0; }
        .store-sub { color:#94a3b8; margin-top:4px; }
        </style>
        <div class="store-kicker">TH PROGRAMAÇÃO</div>
        <div class="store-title">THIALLISSON STORE</div>
        <div class="store-sub">Sua central privada de aplicativos e soluções digitais.</div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    top1, top2, top3, top4 = st.columns([1, 1, 1, 1])
    top1.metric("Projetos cadastrados", len(projects))
    top2.metric("Em desenvolvimento", sum(p.get("status") == "Em desenvolvimento" for p in projects))
    top3.metric("Disponíveis", sum(p.get("status") == "Disponível" for p in projects))
    with top4:
        st.write("")
        if st.button("Sair da conta", use_container_width=True):
            st.session_state.authenticated = False
            st.rerun()

    st.divider()
    tab_projects, tab_manage, tab_about = st.tabs(
        ["🧩 Meus aplicativos", "➕ Gerenciar projetos", "ℹ️ Sobre a Store"]
    )

    with tab_projects:
        search = st.text_input("Buscar aplicativo", placeholder="Digite o nome ou categoria...")
        categories = ["Todas"] + sorted({p.get("category", "Sem categoria") for p in projects})
        selected_category = st.selectbox("Categoria", categories)
        filtered = [
            p for p in projects
            if (selected_category == "Todas" or p.get("category") == selected_category)
            and (search.lower() in (p.get("name", "") + " " + p.get("description", "") + " " + p.get("category", "")).lower())
        ]
        if not filtered:
            st.info("Nenhum aplicativo encontrado.")
        else:
            cols = st.columns(3)
            for i, project in enumerate(filtered):
                with cols[i % 3]:
                    project_card(project)

    with tab_manage:
        st.subheader("Cadastrar novo aplicativo")
        with st.form("new_project", clear_on_submit=True):
            c1, c2 = st.columns(2)
            name = c1.text_input("Nome do aplicativo *")
            category = c2.selectbox(
                "Categoria",
                ["Controle Financeiro", "Logística e Estoque", "Gestão Administrativa",
                 "Gestão Empresarial", "Outros"],
            )
            description = st.text_area("Descrição")
            c3, c4 = st.columns(2)
            url = c3.text_input("Link do aplicativo", placeholder="https://...")
            status = c4.selectbox("Status", ["Em desenvolvimento", "Disponível", "Em manutenção"])
            c5, c6 = st.columns(2)
            emoji = c5.selectbox("Ícone", ["🧩", "💰", "📦", "👥", "📊", "🛠️", "🚀", "🏢"])
            image = c6.text_input("URL de imagem (opcional)")
            add = st.form_submit_button("Adicionar aplicativo", use_container_width=True)
        if add:
            if not name.strip():
                st.error("Informe o nome do aplicativo.")
            elif url.strip() and not url.strip().startswith(("https://", "http://")):
                st.error("O link precisa começar com https:// ou http://.")
            else:
                projects.append({
                    "id": str(uuid.uuid4()),
                    "name": name.strip(),
                    "category": category,
                    "description": description.strip(),
                    "url": url.strip(),
                    "status": status,
                    "emoji": emoji,
                    "image": image.strip(),
                })
                save_projects(projects)
                st.success("Aplicativo cadastrado.")
                st.rerun()

        st.divider()
        st.subheader("Editar ou excluir aplicativos")
        if not projects:
            st.info("Ainda não há projetos cadastrados.")
        for project in projects:
            with st.expander(f"{project.get('emoji', '🧩')} {project.get('name', 'Sem nome')}"):
                with st.form(f"edit_{project['id']}"):
                    e1, e2 = st.columns(2)
                    new_name = e1.text_input("Nome", value=project.get("name", ""))
                    new_category = e2.text_input("Categoria", value=project.get("category", ""))
                    new_description = st.text_area("Descrição", value=project.get("description", ""))
                    e3, e4 = st.columns(2)
                    new_url = e3.text_input("Link", value=project.get("url", ""))
                    status_options = ["Em desenvolvimento", "Disponível", "Em manutenção"]
                    old_status = project.get("status", "Em desenvolvimento")
                    new_status = e4.selectbox(
                        "Status", status_options,
                        index=status_options.index(old_status) if old_status in status_options else 0,
                    )
                    new_emoji = st.text_input("Ícone/emoji", value=project.get("emoji", "🧩"))
                    new_image = st.text_input("URL da imagem", value=project.get("image", ""))
                    save = st.form_submit_button("Salvar alterações")
                d1, d2 = st.columns([1, 3])
                with d1:
                    delete = st.button("Excluir projeto", key=f"delete_{project['id']}")
                if save:
                    if not new_name.strip():
                        st.error("O nome não pode ficar vazio.")
                    elif new_url.strip() and not new_url.strip().startswith(("https://", "http://")):
                        st.error("O link precisa começar com https:// ou http://.")
                    else:
                        for item in projects:
                            if item["id"] == project["id"]:
                                item.update({
                                    "name": new_name.strip(),
                                    "category": new_category.strip(),
                                    "description": new_description.strip(),
                                    "url": new_url.strip(),
                                    "status": new_status,
                                    "emoji": new_emoji.strip() or "🧩",
                                    "image": new_image.strip(),
                                })
                        save_projects(projects)
                        st.success("Alterações salvas.")
                        st.rerun()
                if delete:
                    st.session_state[f"confirm_delete_{project['id']}"] = True
                if st.session_state.get(f"confirm_delete_{project['id']}", False):
                    st.warning(f"Confirma a exclusão de {project.get('name')}?")
                    yes, no = st.columns(2)
                    with yes:
                        if st.button("Sim, excluir", key=f"yes_{project['id']}"):
                            save_projects([p for p in projects if p["id"] != project["id"]])
                            st.session_state.pop(f"confirm_delete_{project['id']}", None)
                            st.rerun()
                    with no:
                        if st.button("Cancelar", key=f"no_{project['id']}"):
                            st.session_state.pop(f"confirm_delete_{project['id']}", None)
                            st.rerun()

    with tab_about:
        st.subheader("Sobre a THIALLISSON STORE")
        st.write(
            "Um espaço privado para organizar, apresentar e acompanhar os aplicativos "
            "desenvolvidos por Thiallisson."
        )
        st.write("**Responsável:** Thiallisson")
        st.write("**Versão:** 1.0")
        st.info(
            "Esta versão salva os projetos em um arquivo JSON local. Em hospedagens "
            "com armazenamento efêmero, como o Streamlit Community Cloud, alterações "
            "podem ser perdidas quando o ambiente for reiniciado ou recriado. "
            "Para uso contínuo na nuvem, será necessário configurar armazenamento persistente."
        )


if not is_authenticated():
    login_screen()
else:
    main_app()
