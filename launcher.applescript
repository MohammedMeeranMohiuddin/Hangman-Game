on run
    set appPath to POSIX path of (path to me)
    set gameDirectory to appPath & "Contents/Resources/Hangman"
    set gameExecutable to gameDirectory & "/Hangman"

    tell application "Terminal"
        activate
        do script "cd " & quoted form of gameDirectory & " && " & quoted form of gameExecutable
    end tell
end run
