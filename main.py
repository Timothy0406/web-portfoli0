import flet as ft


def main(page: ft.Page):

    page.title = "Engineering Portfolio"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.window_width = 1250
    page.window_height = 800

    PRIMARY = "#00D4FF"
    BG = "#0B0F19"
    CARD = "#111827"

    state = {"tab": "home"}

    # ================= NAV =================
    def set_tab(tab):
        state["tab"] = tab
        page.controls.clear()
        build()
        page.update()

    # ================= CARD =================
    def card(title, content):
        return ft.Container(
            padding=18,
            border_radius=15,
            bgcolor=CARD,
            shadow=ft.BoxShadow(blur_radius=20, color="#00000066"),
            content=ft.Column(
                [
                    ft.Text(title, size=18, weight="bold"),
                    ft.Container(height=10),
                    content,
                ]
            ),
        )

    # ================= HOME (UNCHANGED) =================
    def home():
        return ft.Container(
            alignment=ft.alignment.Alignment(-1, -1),
            content=ft.Column(
                [
                    card("Student Name", ft.Text("Kakolo Salomo")),
                    card("Module", ft.Text("Computer Programming 1")),
                    card("Student Number", ft.Text("225044072")),
                    card("About This Portfolio",
                         ft.Text("This system represents my 2nd-year engineering showcase portfolio.")),
                ],
                alignment="start",
                horizontal_alignment="start",
                scroll=ft.ScrollMode.AUTO
            )
        )

    # ================= GITHUB (UNCHANGED) =================
    def github():
        return ft.Column([
            card("GitHub Evidence System",
                 ft.Column([
                     ft.Text("✔ Commit History Evidence"),
                     ft.Text("✔ Pull Request Logs"),
                     ft.Text("✔ Code Reviews"),
                     ft.Container(height=10),
                     ft.Container(
                         height=300,
                         width=600,
                         bgcolor="#1F2937",
                         border_radius=12,
                         alignment=ft.alignment.Alignment(0, 0),
                         content=ft.Image(src="C:/Users/DELL/Downloads/WEB_PORTFOLIO KAKOLOS.N/assets/github/github.jpg"),
                     ),
                 ])
            ),

            card("Impact Summary",
                 ft.Text("Engineering module improvements via modular UI design."))
        ])

    # ================= TIMELINE (UNCHANGED) =================
    def timeline():
        return ft.Column([
            card(
                "Upload Timeline Image",
                ft.Container(
                    height=250,
                    width=300,
                    bgcolor="#1F2937",
                    border_radius=12,
                    alignment=ft.alignment.Alignment(0, 0),
                    content=ft.Image(src="C:/Users/DELL/Downloads/WEB_PORTFOLIO KAKOLOS.N/assets/timeline/timeline.jpg"),
                )
            )
        ],
        scroll=ft.ScrollMode.AUTO)

    # ================= MATLAB (FIXED INDENTATION ONLY) =================
    def matlab():
        return ft.Column([
            card(
                "MATLAB Certificate Uploads",
                ft.Column([
                    ft.Row([
                        ft.Container(
                            width=250,
                            height=200,
                            border_radius=12,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            bgcolor="#1F2937",
                            content=ft.Image(src="assets/certificates/WhatsApp Image 2026-06-15 at 12.36.56.jpeg")
                        ),
                        ft.Container(
                            width=250,
                            height=200,
                            border_radius=12,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            bgcolor="#1F2937",
                            content=ft.Image(src="C:/Users/DELL/Downloads/WEB_PORTFOLIO KAKOLOS.N/assets/certificates/WhatsApp Image 2026-06-15 at 12.36.57.jpeg")
                        ),
                        ft.Container(
                            width=250,
                            height=200,
                            border_radius=12,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            bgcolor="#1F2937",
                            content=ft.Image(src="C:/Users/DELL/Downloads/WEB_PORTFOLIO KAKOLOS.N/assets/certificates/WhatsApp Image 2026-06-15 at 12.36.58.jpeg")
                        ),
                        ft.Container(
                            width=250,
                            height=200,
                            border_radius=12,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            bgcolor="#1F2937",
                            content=ft.Image(src="C:/Users/DELL/Downloads/WEB_PORTFOLIO KAKOLOS.N/assets/certificates/WhatsApp Image 2026-06-15 at 12.36.59 (1).jpeg")
                        ),
                    ]),

                    ft.Container(height=10),

                    ft.Row([
                        ft.Container(
                            width=250,
                            height=200,
                            border_radius=12,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            bgcolor="#1F2937",
                            content=ft.Image(src="C:/Users/DELL/Downloads/WEB_PORTFOLIO KAKOLOS.N/assets/certificates/WhatsApp Image 2026-06-15 at 12.36.59.jpeg")
                        ),
                        ft.Container(
                            width=250,
                            height=200,
                            border_radius=12,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            bgcolor="#1F2937",
                            content=ft.Image(src="C:/Users/DELL/Downloads/WEB_PORTFOLIO KAKOLOS.N/assets/certificates/WhatsApp Image 2026-06-15 at 12.37.00 (1).jpeg")
                        ),
                        ft.Container(
                            width=250,
                            height=200,
                            border_radius=12,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            bgcolor="#1F2937",
                            content=ft.Image(src="C:/Users/DELL/Downloads/WEB_PORTFOLIO KAKOLOS.N/assets/certificates/WhatsApp Image 2026-06-15 at 12.37.00.jpeg")
                        ),
                    ]),
                ])
            )
        ],
        scroll=ft.ScrollMode.AUTO)

    # ================= BLOG (UNCHANGED) =================
    def blog():
        return ft.Column([
            card(
                "Video Upload Area",
                ft.Container(
                    height=300,
                    bgcolor="#1F2937",
                    border_radius=12,
                    alignment=ft.alignment.Alignment(0, 0),
                    content=ft.Text("C:/Users/DELL/Downloads/web_portfolio/assets/blog/video.mp4"),
                )
            )
        ],
        scroll=ft.ScrollMode.AUTO)

    # ================= TOP NAV BUTTON =================
    def nav_button(emoji, label, tab):
        active = state["tab"] == tab

        return ft.Container(
            on_click=lambda e: set_tab(tab),
            padding=10,
            border_radius=40,
            bgcolor="#1E293B" if active else "#0F172A",
            content=ft.Column(
                [
                    ft.Container(
                        width=45,
                        height=45,
                        border_radius=25,
                        bgcolor=PRIMARY if active else "#334155",
                        alignment=ft.alignment.Alignment(0, 0),
                        content=ft.Text(emoji, size=20),
                    ),
                    ft.Text(label, size=11, color="white"),
                ],
                alignment="center",
                horizontal_alignment="center",
            ),
        )

    # ================= TOP NAV =================
    def top_nav():
        return ft.Container(
            padding=10,
            bgcolor="#0F172A",
            content=ft.Row(
                [
                    ft.Row(
                        [
                            ft.Container(
                                width=150,
                                height=150,
                                border_radius=100,
                                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                content=ft.Image(
                                    src="assets/profile/profile.jpg",
                                    fit="cover"
                                ),
                            ),
                            ft.Text("ENGINEERING PORTFOLIO", weight="bold"),
                        ],
                        spacing=10,
                    ),

                    ft.Container(expand=True),

                    nav_button("🏠", "Home", "home"),
                    nav_button("💻", "GitHub", "github"),
                    nav_button("⏳", "Timeline", "timeline"),
                    nav_button("📊", "MATLAB", "matlab"),
                    nav_button("📘", "Blog", "blog"),
                ]
            ),
        )

    # ================= ROUTER =================
    def content():
        return {
            "home": home,
            "github": github,
            "timeline": timeline,
            "matlab": matlab,
            "blog": blog
        }[state["tab"]]()

    # ================= LAYOUT =================
    def build():

        left_panel = ft.Container(
            width=220,
            bgcolor="#1E3A8A",
            content=ft.Column([], spacing=10),
        )

        page.add(
            ft.Column(
                [
                    top_nav(),
                    ft.Row(
                        [
                            left_panel,
                            ft.Container(
                                expand=True,
                                padding=25,
                                content=content(),
                            ),
                        ],
                        expand=True,
                    ),
                ]
            )
        )

    build()


ft.run(main)