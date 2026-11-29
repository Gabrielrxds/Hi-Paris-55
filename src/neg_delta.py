import pandas as pd, numpy as np
def to_delta(F):
    f=F.neg2_hit_in_scope_frac; m_all=f*F.neg2_V_in_scope_mean+(1-f)*F.neg2_V_out_scope_mean
    out=pd.DataFrame({"id":F.id})
    for c in ["neg2_cue_count_log","neg2_scope_word_frac","neg2_hit_in_scope_frac","neg2_pos_negated_frac","neg2_neg_negated_frac","neg2_V_polarity_mass_negated","neg2_contrast_present"]:
        out[c]=F[c]
    out["neg2_dV_contrast"]=F.neg2_V_after_contrast_mean-F.neg2_V_before_contrast_mean
    out["neg2_dV_last"]=F.neg2_V_last_clause_mean-m_all
    return out.astype({c:"float32" for c in out.columns if c!="id"})
