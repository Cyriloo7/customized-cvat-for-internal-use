// Copyright (C) CVAT.ai Corporation
//
// SPDX-License-Identifier: MIT

import React from 'react';
import { useSelector } from 'react-redux';
import { CombinedState } from 'reducers';
import PasswordChangeCard from './password-change-card';
import ApiTokensCard from './api-tokens-card';

interface Props {
    isPasswordChangeEnabled: boolean;
}

function SecurityContent({ isPasswordChangeEnabled }: Props): JSX.Element {
    // Get current user info from Redux
    const user = useSelector((state: CombinedState) => state.auth.user);

    // Check if user is superuser
    const isSuperUser = !!user?.isSuperuser;

    return (
        <div className='cvat-security-content'>
            {isSuperUser && isPasswordChangeEnabled && <PasswordChangeCard />}
            {isSuperUser && <ApiTokensCard />}
            {!isSuperUser && (
                <p style={{ color: 'gray', textAlign: 'center', marginTop: '1rem' }}>
                    🔒 Access restricted. Only superusers can change passwords or create API tokens.
                </p>
            )}
        </div>
    );
}

export default React.memo(SecurityContent);
