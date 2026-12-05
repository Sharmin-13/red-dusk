# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 420 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 423 |
| message | `Command('start')` | `start` | 427 |
| message | `Reg.code` | `reg` | 467 |
| message | `Command('language')` | `language_command` | 493 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 498 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 507 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 510 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 513 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 519 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 524 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 530 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 536 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 543 |
| callback_query | `F.data == 'am_game'` | `am_game` | 552 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 559 |
| callback_query | `F.data == 'am_events'` | `am_events` | 564 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 570 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 576 |
| callback_query | `F.data == 'am_help'` | `am_help` | 582 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 593 |
| message | `Command('ping')` | `ping_cmd` | 600 |
| message | `Command('help')` | `helpm` | 609 |
| message | `F.text == '❓ راهنما'` | `helpm` | 609 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 622 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 659 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 669 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 677 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 683 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 687 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 709 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 726 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 733 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 752 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 766 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 773 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 786 |
| message | `P.missile_point` | `mp_do` | 791 |
| message | `P.missile_count` | `mc_do` | 799 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 831 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 839 |
| message | `P.march_src` | `march_src` | 851 |
| message | `P.march_dst` | `march_dst` | 858 |
| message | `P.march_hr` | `march_hr` | 865 |
| message | `P.march_forces` | `march_forces` | 873 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 917 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 923 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 927 |
| message | `P.tweet` | `tweet_do` | 933 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 957 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 962 |
| message | `P.add_role` | `role_do` | 966 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 980 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 987 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 993 |
| message | `P.tga` | `tga_do` | 997 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 1006 |
| message | `P.tga2` | `tga2_do` | 1010 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 1019 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 1035 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1070 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1075 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1082 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1094 |
| message | `P.lq` | `lq_do` | 1099 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1108 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1114 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1122 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1127 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1136 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1145 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1152 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1160 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1166 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1172 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1178 |
| message | `A.opec_price` | `op_price` | 1183 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1196 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1214 |
| message | `A.shop_item` | `shop_save` | 1231 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1267 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1275 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1300 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1329 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1333 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1351 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1358 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1362 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1374 |
| message | `A.eval_` | `eval_do` | 1381 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1401 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1421 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1429 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1437 |
| message | `A.pr` | `pr_do` | 1442 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1455 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1466 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1476 |
| message | `A.pe` | `pe_do` | 1484 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1517 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1527 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1544 |
| message | `A.ue_state` | `ue_save` | 1555 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1576 |
| message | `A.inf` | `inf_do` | 1581 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1593 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1608 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1620 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1634 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1647 |
| message | `A.blv_state` | `blv_save` | 1653 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1669 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1681 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1697 |
| message | `A.cap` | `cap_do` | 1713 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1729 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1736 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1742 |
| message | `A.ab_name` | `ab_name` | 1747 |
| message | `A.ab_restype` | `ab_restype` | 1755 |
| message | `A.ab_per` | `ab_per` | 1761 |
| message | `A.ab_cost` | `ab_cost` | 1768 |
| message | `A.ab_max` | `ab_max` | 1775 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1786 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1796 |
| message | `A.sc` | `sc_do` | 1807 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1829 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1838 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1842 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1856 |
| message | `A.parl_state` | `ps_save` | 1861 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1881 |
| message | `A.reset_confirm` | `rs_do` | 1886 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1897 |
| message | `A.kick_confirm` | `kk_do` | 1902 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1911 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1916 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1920 |
| message | `A.mkey` | `mkey_do` | 1924 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1931 |
| message | `A.media` | `media_do` | 1936 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1945 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1949 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1955 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1965 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1971 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1975 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1987 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1992 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1997 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 2007 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 2011 |
| message | `A.slog` | `slog_do` | 2015 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 2026 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 2031 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 2035 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 2039 |
| message | `A.wipe_confirm` | `wa_do` | 2043 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 2051 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 2057 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 2105 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 2121 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 2124 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 2127 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 2130 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 2133 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 2137 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 2153 |
| message | `A.modif_pct` | `mdf_save` | 2161 |
