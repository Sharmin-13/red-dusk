# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 405 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 408 |
| message | `Command('start')` | `start` | 412 |
| message | `Reg.code` | `reg` | 452 |
| message | `Command('language')` | `language_command` | 478 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 483 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 492 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 495 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 498 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 504 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 509 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 515 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 521 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 528 |
| callback_query | `F.data == 'am_game'` | `am_game` | 537 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 544 |
| callback_query | `F.data == 'am_events'` | `am_events` | 549 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 555 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 561 |
| callback_query | `F.data == 'am_help'` | `am_help` | 567 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 578 |
| message | `Command('ping')` | `ping_cmd` | 585 |
| message | `Command('help')` | `helpm` | 594 |
| message | `F.text == '❓ راهنما'` | `helpm` | 594 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 607 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 644 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 654 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 662 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 668 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 672 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 694 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 705 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 712 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 731 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 745 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 752 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 765 |
| message | `P.missile_point` | `mp_do` | 770 |
| message | `P.missile_count` | `mc_do` | 778 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 810 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 818 |
| message | `P.march_src` | `march_src` | 830 |
| message | `P.march_dst` | `march_dst` | 837 |
| message | `P.march_hr` | `march_hr` | 844 |
| message | `P.march_forces` | `march_forces` | 852 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 896 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 902 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 906 |
| message | `P.tweet` | `tweet_do` | 912 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 936 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 941 |
| message | `P.add_role` | `role_do` | 945 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 959 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 966 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 972 |
| message | `P.tga` | `tga_do` | 976 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 985 |
| message | `P.tga2` | `tga2_do` | 989 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 998 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 1014 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1049 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1054 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1061 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1073 |
| message | `P.lq` | `lq_do` | 1078 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1087 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1093 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1101 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1106 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1115 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1124 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1131 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1139 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1145 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1151 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1157 |
| message | `A.opec_price` | `op_price` | 1162 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1175 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1193 |
| message | `A.shop_item` | `shop_save` | 1210 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1246 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1254 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1279 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1308 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1312 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1330 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1337 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1341 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1353 |
| message | `A.eval_` | `eval_do` | 1360 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1380 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1400 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1408 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1416 |
| message | `A.pr` | `pr_do` | 1421 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1434 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1445 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1455 |
| message | `A.pe` | `pe_do` | 1463 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1496 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1506 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1523 |
| message | `A.ue_state` | `ue_save` | 1534 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1555 |
| message | `A.inf` | `inf_do` | 1560 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1572 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1584 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1593 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1605 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1616 |
| message | `A.blv_state` | `blv_save` | 1622 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1636 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1642 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1650 |
| message | `A.cap` | `cap_do` | 1661 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1667 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1672 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1676 |
| message | `A.ab_name` | `ab_name` | 1681 |
| message | `A.ab_restype` | `ab_restype` | 1686 |
| message | `A.ab_per` | `ab_per` | 1692 |
| message | `A.ab_cost` | `ab_cost` | 1699 |
| message | `A.ab_max` | `ab_max` | 1706 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1715 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1722 |
| message | `A.sc` | `sc_do` | 1729 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1749 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1758 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1762 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1770 |
| message | `A.parl_state` | `ps_save` | 1775 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1786 |
| message | `A.reset_confirm` | `rs_do` | 1791 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1798 |
| message | `A.kick_confirm` | `kk_do` | 1803 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1811 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1816 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1820 |
| message | `A.mkey` | `mkey_do` | 1824 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1828 |
| message | `A.media` | `media_do` | 1833 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1842 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1846 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1852 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1862 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1868 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1872 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1884 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1889 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1894 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1904 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1908 |
| message | `A.slog` | `slog_do` | 1912 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 1920 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 1925 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 1929 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 1933 |
| message | `A.wipe_confirm` | `wa_do` | 1937 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 1945 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 1951 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 1994 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 2010 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 2013 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 2016 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 2019 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 2022 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 2026 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 2042 |
| message | `A.modif_pct` | `mdf_save` | 2050 |
