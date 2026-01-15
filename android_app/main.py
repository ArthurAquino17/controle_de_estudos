from __future__ import annotations

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty
from kivy.uix.label import Label

from storage import (
    add_book,
    add_session,
    current_streak_days,
    list_books,
    list_sessions,
    total_minutes_last_days,
    total_minutes_today,
)

KV = """
#:import dp kivy.metrics.dp
<DashboardTab>:
    orientation: "vertical"
    spacing: dp(12)
    padding: dp(16)

    BoxLayout:
        size_hint_y: None
        height: dp(120)
        spacing: dp(12)
        StatCard:
            title: "Hoje"
            value: root.today_value
        StatCard:
            title: "7 dias"
            value: root.week_value
        StatCard:
            title: "Sequencia"
            value: root.streak_value

    BoxLayout:
        size_hint_y: None
        height: dp(140)
        orientation: "vertical"
        spacing: dp(8)

        Label:
            text: "Registrar sessao"
            bold: True
            size_hint_y: None
            height: dp(24)

        TextInput:
            id: topic_input
            hint_text: "Topico"
            multiline: False
        TextInput:
            id: minutes_input
            hint_text: "Minutos"
            multiline: False
            input_filter: "int"
        Button:
            text: "Salvar"
            size_hint_y: None
            height: dp(44)
            on_release: root.save_session(topic_input.text, minutes_input.text)

    BoxLayout:
        size_hint_y: None
        height: dp(32)
        Label:
            text: "Ultimas sessoes"
            bold: True

    ScrollView:
        SessionsList:
            id: sessions_list
            size_hint_y: None
            height: self.minimum_height

<SessionsTab>:
    orientation: "vertical"
    spacing: dp(12)
    padding: dp(16)

    BoxLayout:
        size_hint_y: None
        height: dp(32)
        Label:
            text: "Sessoes registradas"
            bold: True

    ScrollView:
        SessionsList:
            id: sessions_list
            size_hint_y: None
            height: self.minimum_height

<BooksTab>:
    orientation: "vertical"
    spacing: dp(12)
    padding: dp(16)

    BoxLayout:
        size_hint_y: None
        height: dp(32)
        Label:
            text: "Livros em acompanhamento"
            bold: True

    GridLayout:
        cols: 2
        spacing: dp(8)
        size_hint_y: None
        height: self.minimum_height
        TextInput:
            id: title_input
            hint_text: "Titulo"
            multiline: False
        TextInput:
            id: author_input
            hint_text: "Autor"
            multiline: False
        TextInput:
            id: topic_input
            hint_text: "Topico"
            multiline: False
        Spinner:
            id: status_input
            text: "Lendo"
            values: ["Lendo", "Planejado", "Concluido"]
        TextInput:
            id: pages_total
            hint_text: "Paginas totais"
            multiline: False
            input_filter: "int"
        TextInput:
            id: pages_read
            hint_text: "Paginas lidas"
            multiline: False
            input_filter: "int"

    Button:
        text: "Adicionar"
        size_hint_y: None
        height: dp(44)
        on_release: root.save_book(title_input.text, author_input.text, topic_input.text,
            status_input.text, pages_total.text, pages_read.text)

    BoxLayout:
        size_hint_y: None
        height: dp(32)
        Label:
            text: "Livros"
            bold: True

    ScrollView:
        BooksList:
            id: books_list
            size_hint_y: None
            height: self.minimum_height

<StatCard@BoxLayout>:
    title: ""
    value: ""
    orientation: "vertical"
    padding: dp(8)
    canvas.before:
        Color:
            rgba: 0.95, 0.95, 0.98, 1
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [12]
    Label:
        text: root.title
        font_size: "12sp"
        color: 0.4, 0.4, 0.45, 1
    Label:
        text: root.value
        font_size: "22sp"
        bold: True

<SessionsList@GridLayout>:
    cols: 1
    spacing: dp(6)
    size_hint_y: None
    height: self.minimum_height

<BooksList@GridLayout>:
    cols: 1
    spacing: dp(6)
    size_hint_y: None
    height: self.minimum_height

<MainRoot>:
    orientation: "vertical"

    BoxLayout:
        size_hint_y: None
        height: dp(56)
        canvas.before:
            Color:
                rgba: 0.07, 0.1, 0.14, 1
            Rectangle:
                pos: self.pos
                size: self.size
        Label:
            text: "Controle de Estudos"
            color: 0.95, 0.95, 0.98, 1
            bold: True

    TabbedPanel:
        do_default_tab: False
        TabbedPanelItem:
            text: "Dashboard"
            DashboardTab:
                id: dashboard_tab
        TabbedPanelItem:
            text: "Sessoes"
            SessionsTab:
                id: sessions_tab
        TabbedPanelItem:
            text: "Livros"
            BooksTab:
                id: books_tab
"""


class DashboardTab(BoxLayout):
    today_value = StringProperty("0 min")
    week_value = StringProperty("0 min")
    streak_value = StringProperty("0 dias")

    def on_kv_post(self, base_widget):
        self.refresh()

    def refresh(self) -> None:
        self.today_value = f"{total_minutes_today()} min"
        self.week_value = f"{total_minutes_last_days(7)} min"
        self.streak_value = f"{current_streak_days()} dias"
        self.ids.sessions_list.clear_widgets()
        for session in list_sessions(5):
            self.ids.sessions_list.add_widget(
                Label(text=f"{session['session_date']} - {session['topic']} ({session['minutes']} min)")
            )

    def save_session(self, topic: str, minutes_text: str) -> None:
        topic = topic.strip()
        minutes = int(minutes_text) if minutes_text.strip() else 0
        if not topic or minutes <= 0:
            return
        add_session(topic, minutes)
        self.refresh()


class SessionsTab(BoxLayout):
    def on_kv_post(self, base_widget):
        self.refresh()

    def refresh(self) -> None:
        self.ids.sessions_list.clear_widgets()
        for session in list_sessions(50):
            self.ids.sessions_list.add_widget(
                Label(text=f"{session['session_date']} - {session['topic']} ({session['minutes']} min)")
            )


class BooksTab(BoxLayout):
    def on_kv_post(self, base_widget):
        self.refresh()

    def refresh(self) -> None:
        self.ids.books_list.clear_widgets()
        for book in list_books(50):
            title = book["title"]
            status = book["status"]
            read = book["pages_read"] or 0
            total = book["pages_total"] or 0
            topic = book["topic"] or "Sem topico"
            self.ids.books_list.add_widget(
                Label(text=f"{title} - {status} - {read}/{total} paginas - {topic}")
            )

    def save_book(
        self,
        title: str,
        author: str,
        topic: str,
        status: str,
        pages_total: str,
        pages_read: str,
    ) -> None:
        title = title.strip()
        if not title:
            return
        total = int(pages_total) if pages_total.strip() else 0
        read = int(pages_read) if pages_read.strip() else 0
        add_book(
            title=title,
            author=author.strip() or None,
            status=status,
            pages_total=total or None,
            pages_read=read or None,
            topic=topic.strip() or None,
        )
        self.refresh()


class MainRoot(BoxLayout):
    pass


class StudyControlApp(App):
    def build(self):
        Builder.load_string(KV)
        return MainRoot()


if __name__ == "__main__":
    StudyControlApp().run()
