"""ShareDesk Pro UI changes for the host screen (incoming-only window).

- No "install" card when the app runs as a host without being installed
  (installing is done with the MSI).
- The connection status at the bottom is large and clear, always in Hebrew,
  and says what to do when the host is not ready.

Run from the repository root. Fails if an anchor is missing.
"""
import pathlib
import sys


def edit(path, anchor, replacement):
    path = pathlib.Path(path)
    text = path.read_text(encoding="utf-8")
    if text.count(anchor) != 1:
        sys.exit(f"ERROR: anchor found {text.count(anchor)} times in {path}:\n{anchor}")
    path.write_text(text.replace(anchor, replacement), encoding="utf-8")


home = "flutter/lib/desktop/pages/desktop_home_page.dart"
edit(
    home,
    "    if (isWindows && !bind.isDisableInstallation()) {\n"
    "      if (!bind.mainIsInstalled()) {\n",
    "    if (isWindows && !bind.isDisableInstallation()) {\n"
    "      if (!bind.mainIsInstalled() && !bind.isIncomingOnly()) {\n",
)

conn = "flutter/lib/desktop/pages/connection_page.dart"
edit(
    conn,
    "            Container(\n"
    "              height: 8,\n"
    "              width: 8,\n"
    "              decoration: BoxDecoration(\n"
    "                borderRadius: BorderRadius.circular(4),\n",
    "            Container(\n"
    "              height: isIncomingOnly ? 14 : 8,\n"
    "              width: isIncomingOnly ? 14 : 8,\n"
    "              decoration: BoxDecoration(\n"
    "                borderRadius: BorderRadius.circular(isIncomingOnly ? 7 : 4),\n",
)
edit(
    conn,
    "  _buildConnStatusMsg() {\n"
    "    widget.onSvcStatusChanged?.call();\n"
    "    return Text(\n",
    """  Widget _sharedeskStatusMsg() {
    final String title;
    final String hint;
    final Color color;
    if (_svcStopped.value) {
      title = 'השירות כבוי';
      hint = 'לחץ על הפעלת השירות שמתחת להודעה הזו.';
      color = const Color.fromARGB(255, 224, 79, 95);
    } else if (stateGlobal.svcStatus.value == SvcStatus.ready) {
      title = 'מוכן לחיבור';
      hint = 'מסור את המזהה שלמעלה למי שמתחבר אליך, ולחץ "אשר" כשתופיע בקשת חיבור.';
      color = const Color.fromARGB(255, 30, 150, 90);
    } else if (stateGlobal.svcStatus.value == SvcStatus.connecting) {
      title = 'מתחבר לשרת...';
      hint = 'אם זה נמשך יותר מדקה, בדוק שהמחשב מחובר לאינטרנט.';
      color = kColorWarn;
    } else {
      title = 'אין חיבור לשרת';
      hint =
          'בדוק שהמחשב מחובר לאינטרנט. אם יש חומת אש או אנטי-וירוס, אפשר לתוכנה גישה לרשת, ואז סגור ופתח אותה מחדש.';
      color = const Color.fromARGB(255, 224, 79, 95);
    }
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      mainAxisSize: MainAxisSize.min,
      children: [
        Text(title,
            style: TextStyle(
                fontSize: 18, fontWeight: FontWeight.bold, color: color)),
        const SizedBox(height: 2),
        Text(hint,
            style: TextStyle(
                fontSize: 12.5,
                color: Theme.of(context).textTheme.bodySmall?.color)),
      ],
    );
  }

  _buildConnStatusMsg() {
    widget.onSvcStatusChanged?.call();
    if (bind.isIncomingOnly()) return _sharedeskStatusMsg();
    return Text(
""",
)
print("ShareDesk Pro UI changes applied")
