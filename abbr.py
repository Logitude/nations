from .event_cards import event_card_abbrs
from .nations import all_nation_cards, nation_card_abbrs
from .progress_cards import all_progress_cards, all_colonies, progress_card_abbrs, extension_card_abbrs

abbrs = {**event_card_abbrs, **nation_card_abbrs, **progress_card_abbrs, **extension_card_abbrs}

all_colony_requirement_modifiers = [card.abbr for card in (all_nation_cards + all_progress_cards) if card.colony_requirement_modifier]
