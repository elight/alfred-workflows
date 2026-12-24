on run
  try
    tell application "System Events"
      if not (exists process "Music") then
        display notification "Music is not running" with title "Music suggest more"
        return "Music is not running"
      end if
    end tell

    tell application "Music"
      set theTrack to current track
      set trackID to database ID of theTrack
      try
        set targetTrack to first track of library playlist 1 whose database ID is trackID
      on error
        display notification "Current track is not in your library" with title "Music suggest more"
        return "error: current track is not in your library"
      end try

      set disliked of targetTrack to false
      set favorited of targetTrack to true
      delay 1
      set actualFavorite to favorited of targetTrack
      set actualDisliked to disliked of targetTrack

      if actualFavorite is true and actualDisliked is false then
        display notification "Suggest more applied" with title "Music suggest more"
        return "suggest more"
      else
        display notification "Could not confirm suggest more" with title "Music suggest more"
        return "error: could not confirm suggest more"
      end if
    end tell
  on error errMsg number errNum
    display notification (errNum as text & ": " & errMsg) with title "Music suggest more"
    return errMsg as text
  end try
end run
